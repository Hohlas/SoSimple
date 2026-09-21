"""Task 4 (idea-02): Ступень B — полная OCO-симуляция с издержками и bootstrap.

Execution contract (предрегистрирован, пессимистичный):
  * OHLC трактуется как `mid`; для `BUY STOP` fill = trigger + spread/2 + slippage,
    для `SELL STOP` fill = trigger - spread/2 - slippage (методология 12).
  * Сигнал на закрытии t → ордера на open[t+1] на уровнях `close[t] ± d·ATR` (placement
    `close`) или `corridor_high[t] + d·ATR` / `corridor_low[t] - d·ATR` (placement
    `corridor`, corridor = max high / min low за N=20 баров до t).
  * TTL = H баров: ордер живёт t+1..t+H, срабатывает первое касание любой ноги, вторая
    снимается OCO. Обе ноги на одном баре — whipsaw: симулируются ОБЕ стороны, берётся
    ХУДШАЯ (пессимизм), а не сторона с меньшим пробоем.
  * Выходы: `fixed_H` (timeout через H баров), `fixed_SL_TP` (SL/TP от триггера, double-touch
    внутри бара → SL first), `trailing` (стоп подтягивается за экстремумом на дистанции
    `trail_atr`, по умолчанию = SL).
  * Издержки: pnl_gross — до издержек, pnl_net = gross - (spread + slippage) — полный
    round-trip (вход spread/2+slippage, выход spread/2). Комиссия/своп = 0.
  * Одна позиция одновременно (one_position): окно пропускается, если сигнал приходит
    раньше выхода предыдущей сделки; счётчик `overlap`.

Запрещён грид 396: на val_eval оцениваются 2-3 канона `select_canonical_params` (из
статистики Task 2), максимум PF по сетке — проклятие победителя.
"""
from __future__ import annotations
from dataclasses import dataclass
import numpy as np, pandas as pd

D_GRID = (0.5, 1.0, 1.5)
SPREAD_CANON = 0.4
SLIPPAGE = 0.2
SPREAD_STRESS = 0.8


@dataclass
class OcoTrade:
    entry_time: pd.Timestamp
    exit_time: pd.Timestamp
    side: str  # BUY or SELL
    entry_price: float
    exit_price: float
    pnl_gross: float
    pnl_net: float
    exit_reason: str
    d: float
    spread_mode: str
    placement: str = "close"
    sl_atr: float | None = None
    tp_atr: float | None = None
    exit_mode: str = "fixed_H"
    trigger_price: float | None = None
    atr: float | None = None
    signal_time: pd.Timestamp | None = None


def profit_factor(pnls: list[float]) -> float:
    pnls = np.asarray(pnls, dtype=float)
    if len(pnls) == 0:
        return 0.0
    gross_profit = pnls[pnls > 0].sum()
    gross_loss = -pnls[pnls < 0].sum()
    if gross_loss == 0:
        return float("inf") if gross_profit > 0 else 0.0
    return float(gross_profit / gross_loss)


def stationary_bootstrap_ci(pnls: list[float], expected_block: int = 10,
                            n_resamples: int = 10000, quantile: float = 0.05,
                            seed: int = 0) -> float:
    """Stationary bootstrap Политиса–Романо (не iid). Возвращает quantile-перцентиль PF."""
    rng = np.random.default_rng(seed)
    pnls = np.asarray(pnls, dtype=float)
    n = len(pnls)
    if n == 0:
        return 0.0
    p = 1.0 / expected_block
    pfs = []
    for _ in range(n_resamples):
        idx = []
        i = rng.integers(0, n)
        while len(idx) < n:
            idx.append(i)
            if rng.random() < p:
                i = rng.integers(0, n)
            else:
                i = (i + 1) % n
        sample = pnls[idx[:n]]
        # cap как в statistics/pair_spread/backtest.py:145 — иначе inf в ресэмплах искажает квантиль
        pfs.append(min(profit_factor(sample), 1e6))
    return float(np.quantile(pfs, quantile))


def yearly_pf(trades: list[OcoTrade]) -> dict[int, float]:
    by_year: dict[int, list[float]] = {}
    for t in trades:
        by_year.setdefault(t.entry_time.year, []).append(t.pnl_net)
    return {y: profit_factor(v) for y, v in by_year.items()}


def yearly_breakdown(trades: list[OcoTrade]) -> list[dict]:
    """Yearly PF + gross_profit для effective_profit_years (формула 11-robustness)."""
    by_year: dict[int, list[float]] = {}
    for t in trades:
        by_year.setdefault(t.entry_time.year, []).append(t.pnl_net)
    rows = []
    for y in sorted(by_year):
        pnls = np.asarray(by_year[y], dtype=float)
        rows.append({
            "year": int(y),
            "n_trades": int(len(pnls)),
            "gross_profit": float(pnls[pnls > 0].sum()),
            "gross_loss": float(-pnls[pnls < 0].sum()),
            "net": float(pnls.sum()),
            "pf": profit_factor(pnls),
        })
    return rows


def effective_profit_years(yearly: list[dict]) -> float:
    """1 / sum(share_y^2) по gross_profit годов (методология 11-robustness)."""
    gross = np.array([max(0.0, float(r.get("gross_profit") or 0.0)) for r in yearly], dtype=float)
    total = float(gross.sum())
    if total <= 0.0:
        return 0.0
    shares = gross / total
    return float(1.0 / np.square(shares).sum())


def select_canonical_params(param_stats: dict) -> list[dict]:
    """2–3 канона из статистики Task 2. Вызывается ДО просмотра val_eval PnL.

    d_star (isotonic) + челленджеры ±0.5 в границах [0.3, 2.0]; SL/TP из
    summarize_exit_stats; timeout из хазарда. Результат пишется в
    DATA/oco_straddle/canonical.json вызывающим кодом (run_oco_straddle.py).
    Аудит К2: при param_stats_status != OK — громкий ValueError (BLOCKED Stage B),
    никаких молчаливых констант.
    """
    if param_stats.get("param_stats_status") != "OK":
        raise ValueError(f"refusing to build canonicals from {param_stats.get('param_stats_status')}: "
                         "param statistics missing — Stage B BLOCKED")
    d_star = float(param_stats.get("d_star", 1.0))
    exits = param_stats.get("exits", {})
    hz = param_stats.get("hazard", {})
    sl = float(exits.get("SL_atr", 1.5))
    tp = float(exits.get("TP_atr", 2.0))
    timeout = int(hz.get("timeout_bars", 6))
    ds = sorted({round(x, 2) for x in (d_star - 0.5, d_star, d_star + 0.5) if 0.3 <= x <= 2.0})
    return [{"d": d, "sl_atr": sl, "tp_atr": tp, "timeout_bars": timeout,
             "placement": "close", "source": "isotonic_task2"} for d in ds]


def _resolve_atr(w, ohlc: pd.DataFrame, sig_idx: int) -> float | None:
    if "ATR" in w and pd.notna(w["ATR"]) and float(w["ATR"]) > 0:
        return float(w["ATR"])
    if "atr14" in ohlc.columns:
        v = ohlc.loc[sig_idx, "atr14"]
        if pd.notna(v) and float(v) > 0:
            return float(v)
    return None


def _simulate_exit(side: str, trigger: float, exec_idx: int, ohlc: pd.DataFrame,
                   atr: float, horizon_bars: int, exit_mode: str,
                   sl_atr: float | None, tp_atr: float | None,
                   trail_atr: float | None) -> tuple[int, float, str] | None:
    """Симуляция выхода для одной стороны. Возвращает (exit_idx, exit_price, reason) или None."""
    n = len(ohlc)
    timeout_idx = exec_idx + horizon_bars
    if timeout_idx >= n:
        return None
    if exit_mode == "fixed_H":
        return timeout_idx, float(ohlc.loc[timeout_idx, "open"]), "timeout"

    sl = (sl_atr if sl_atr is not None else 1.5) * atr
    if exit_mode == "fixed_SL_TP":
        tp = (tp_atr if tp_atr is not None else 2.0) * atr
        if side == "BUY":
            stop, target = trigger - sl, trigger + tp
        else:
            stop, target = trigger + sl, trigger - tp
        for j in range(exec_idx + 1, timeout_idx + 1):
            hi, lo = float(ohlc.loc[j, "high"]), float(ohlc.loc[j, "low"])
            if side == "BUY":
                hit_sl, hit_tp = lo <= stop, hi >= target
            else:
                hit_sl, hit_tp = hi >= stop, lo <= target
            if hit_sl:  # double-touch → SL first (пессимизм)
                return j, stop, "sl"
            if hit_tp:
                return j, target, "tp"
        return timeout_idx, float(ohlc.loc[timeout_idx, "open"]), "timeout"

    if exit_mode in ("trailing", "two_regime"):
        base_trail = (trail_atr if trail_atr is not None else (sl_atr if sl_atr is not None else 1.5)) * atr

        def _trail_dist(bars_held: int) -> float:
            # two_regime: бары 1-2 → 1.5·SL0 («даём развернуться»), бары 3+ → 1.0·SL0
            # (предзарегистрировано Task 7; те же множители, что stage_d.two_regime_trailing).
            if exit_mode == "two_regime":
                return (1.5 if bars_held <= 2 else 1.0) * sl
            return base_trail

        if side == "BUY":
            stop = trigger - sl
            ext = float(ohlc.loc[exec_idx, "high"])
            for j in range(exec_idx + 1, timeout_idx + 1):
                lo = float(ohlc.loc[j, "low"])
                if lo <= stop:
                    return j, stop, "trailing"
                ext = max(ext, float(ohlc.loc[j, "high"]))
                stop = max(stop, ext - _trail_dist(j - exec_idx))
        else:
            stop = trigger + sl
            ext = float(ohlc.loc[exec_idx, "low"])
            for j in range(exec_idx + 1, timeout_idx + 1):
                hi = float(ohlc.loc[j, "high"])
                if hi >= stop:
                    return j, stop, "trailing"
                ext = min(ext, float(ohlc.loc[j, "low"]))
                stop = min(stop, ext + _trail_dist(j - exec_idx))
        return timeout_idx, float(ohlc.loc[timeout_idx, "open"]), "timeout"

    raise ValueError(f"unknown exit_mode {exit_mode!r}")


def run_oco_backtest(windows: pd.DataFrame, ohlc: pd.DataFrame, d: float, spread: float = 0.4,
                     slippage: float = 0.2, horizon_bars: int = 3, fill_contract: str = "pessimistic",
                     placement: str = "close", exit_mode: str = "fixed_H",
                     sl_atr: float | None = None, tp_atr: float | None = None,
                     trail_atr: float | None = None, one_position: bool = False,
                     corridor_n: int = 20) -> list[OcoTrade]:
    # windows: колонки time, ATR, close (close сигнала)
    # ohlc: time, open, high, low, close, ATR/atr14
    # Оба time приводим к datetime64: на реальных данных scores parse_dates→datetime64,
    # OHLC читается как object, и без приведения ключи словаря не совпадут (join → 0 сделок).
    ohlc = ohlc.copy()
    ohlc["time"] = pd.to_datetime(ohlc["time"])
    ohlc = ohlc.sort_values("time").reset_index(drop=True)
    time_to_idx = {t: i for i, t in enumerate(ohlc["time"])}
    trades: list[OcoTrade] = []
    skipped = {"missing_atr": 0, "missing_close": 0, "no_trigger": 0, "incomplete_horizon": 0,
               "overlap": 0, "missing_corridor": 0}
    n_ambiguous = 0
    last_exit: pd.Timestamp | None = None
    cost = spread + slippage

    for _, w in windows.sort_values("time").iterrows():
        sig_time = pd.to_datetime(w["time"])
        if sig_time not in time_to_idx:
            continue
        sig_idx = time_to_idx[sig_time]
        if sig_idx + 1 >= len(ohlc):
            skipped["incomplete_horizon"] += 1
            continue
        if one_position and last_exit is not None and sig_time < last_exit:
            skipped["overlap"] += 1
            continue
        atr = _resolve_atr(w, ohlc, sig_idx)
        if atr is None:
            skipped["missing_atr"] += 1
            continue
        # Цена решения: close[t] из OHLC (никаких фабрикованных 100)
        if "close" in w and pd.notna(w["close"]):
            base_close = float(w["close"])
        elif "close" in ohlc.columns and pd.notna(ohlc.loc[sig_idx, "close"]):
            base_close = float(ohlc.loc[sig_idx, "close"])
        else:
            skipped["missing_close"] += 1
            continue
        if placement == "close":
            upper, lower = base_close + d * atr, base_close - d * atr
        elif placement == "corridor":
            lo = max(0, sig_idx - corridor_n + 1)
            ch = ohlc.loc[lo:sig_idx, "high"].max()
            cl = ohlc.loc[lo:sig_idx, "low"].min()
            if pd.isna(ch) or pd.isna(cl):
                skipped["missing_corridor"] += 1
                continue
            upper, lower = float(ch) + d * atr, float(cl) - d * atr
        else:
            raise ValueError(f"unknown placement {placement!r}")
        # TTL=H (amendment К7): первое касание в барах t+1..t+H; вторая нога снимается OCO.
        exec_idx, hit_up, hit_dn = None, False, False
        for j in range(sig_idx + 1, min(sig_idx + 1 + horizon_bars, len(ohlc))):
            hu, hd = ohlc.loc[j, "high"] >= upper, ohlc.loc[j, "low"] <= lower
            if hu or hd:
                exec_idx, hit_up, hit_dn = j, bool(hu), bool(hd)
                break
        if exec_idx is None:
            skipped["no_trigger"] += 1
            continue
        bar_time = ohlc.loc[exec_idx, "time"]
        candidates: list[tuple[str, float, tuple[int, float, str]]] = []
        if hit_up:
            r = _simulate_exit("BUY", upper, exec_idx, ohlc, atr, horizon_bars,
                               exit_mode, sl_atr, tp_atr, trail_atr)
            if r is not None:
                candidates.append(("BUY", upper, r))
        if hit_dn:
            r = _simulate_exit("SELL", lower, exec_idx, ohlc, atr, horizon_bars,
                               exit_mode, sl_atr, tp_atr, trail_atr)
            if r is not None:
                candidates.append(("SELL", lower, r))
        if not candidates:
            skipped["incomplete_horizon"] += 1
            continue
        if hit_up and hit_dn:
            n_ambiguous += 1
        # Для whipsaw пессимизм: берём сторону с ХУДШИМ gross. Для одиночного касания —
        # единственного кандидата. Победитель по gross ниже (или первый при равенстве).
        def gross_of(cand) -> float:
            side, trig, (_, ex_px, _) = cand
            return (ex_px - trig) if side == "BUY" else (trig - ex_px)
        side, trigger, (exit_idx, exit_price, exit_reason) = min(candidates, key=gross_of)
        raw_gross = gross_of((side, trigger, (exit_idx, exit_price, exit_reason)))
        entry_price = (trigger + spread / 2 + slippage) if side == "BUY" else (trigger - spread / 2 - slippage)
        trades.append(OcoTrade(
            entry_time=bar_time, exit_time=ohlc.loc[exit_idx, "time"], side=side,
            entry_price=float(entry_price), exit_price=float(exit_price),
            pnl_gross=float(raw_gross), pnl_net=float(raw_gross - cost),
            exit_reason=exit_reason, d=float(d), spread_mode=f"spread_{spread}",
            placement=placement, sl_atr=sl_atr, tp_atr=tp_atr, exit_mode=exit_mode,
            trigger_price=float(trigger), atr=float(atr), signal_time=sig_time))
        last_exit = ohlc.loc[exit_idx, "time"]

    run_oco_backtest.last_skipped = skipped
    run_oco_backtest.last_diagnostics = {
        "ambiguous_same_bar_rate": float(n_ambiguous / len(trades)) if trades else 0.0,
        "n_ambiguous_same_bar": int(n_ambiguous),
        "n_trades": int(len(trades)),
        "placement": placement,
        "exit_mode": exit_mode,
    }
    return trades


def compare_vs_baseline(trades: list[OcoTrade], baseline_trades: list[OcoTrade]) -> dict:
    """Сравнение net PF стратегии с baseline (time+ATR) — диагностика, не gate."""
    pf = profit_factor([t.pnl_net for t in trades])
    base_pf = profit_factor([t.pnl_net for t in baseline_trades])
    return {"pf_net": float(pf), "baseline_pf_net": float(base_pf),
            "delta_pf": float(pf - base_pf), "n_trades": int(len(trades)),
            "n_baseline": int(len(baseline_trades))}


def export_trade_bars(trades: list[OcoTrade], ohlc: pd.DataFrame) -> pd.DataFrame:
    """Побаровые траектории сделок (питает Stage D).

    Колонки: trade_id,bars_held,close,mae_so_far_atr,mfe_so_far_atr,momentum_2b_atr —
    MAE/MFE-so-far от цены триггера в ATR, momentum за 2 бара в направлении сделки.
    """
    o = ohlc.copy()
    o["time"] = pd.to_datetime(o["time"])
    o = o.sort_values("time").reset_index(drop=True)
    idx = {t: i for i, t in enumerate(o["time"])}
    rows = []
    for tid, t in enumerate(trades):
        if t.entry_time not in idx:
            continue
        i = idx[t.entry_time]
        j_exit = idx.get(t.exit_time, i)
        atr = t.atr
        if atr is None or not np.isfinite(atr) or atr <= 0:
            atr = float(o.loc[i, "atr14"]) if "atr14" in o.columns else np.nan
        if not np.isfinite(atr) or atr <= 0:
            continue
        trig = t.trigger_price if t.trigger_price is not None else t.entry_price
        mfe, mae = 0.0, 0.0
        for b in range(1, j_exit - i + 1):
            j = i + b
            if j >= len(o):
                break
            hi, lo = float(o.loc[j, "high"]), float(o.loc[j, "low"])
            if t.side == "BUY":
                mfe = max(mfe, (hi - trig) / atr)
                mae = max(mae, (trig - lo) / atr)
            else:
                mfe = max(mfe, (trig - lo) / atr)
                mae = max(mae, (hi - trig) / atr)
            close = float(o.loc[j, "close"])
            back = 2 if j - 2 >= i else (j - i)
            mom = (close - float(o.loc[j - back, "close"])) / atr
            if t.side == "SELL":
                mom = -mom
            bar_time = pd.to_datetime(o.loc[j, "time"])
            atr_t = float(o.loc[j, "atr14"]) if "atr14" in o.columns and pd.notna(o.loc[j, "atr14"]) else atr
            rows.append({"trade_id": int(tid), "bars_held": int(b), "close": close,
                         "mae_so_far_atr": float(mae), "mfe_so_far_atr": float(mfe),
                         "momentum_2b_atr": float(mom),
                         "atr_t": float(atr_t),
                         "sin_hour": float(np.sin(2 * np.pi * bar_time.hour / 24)),
                         "cos_hour": float(np.cos(2 * np.pi * bar_time.hour / 24))})
    return pd.DataFrame(rows)
