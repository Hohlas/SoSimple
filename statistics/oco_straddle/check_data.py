"""Task 2 (idea-02): верификация данных, OHLC-выравнивание, ATR-проверка и статистика
параметров OCO-стрэддла (MFE/MAE, isotonic-кривая пробоя, хазард удержания).

Вся статистика параметров считается ТОЛЬКО на train+val_select (time <= 2023-01-01),
чтобы не подсматривать OOS. ATR-роли не смешиваются (аудит У6):
  * геометрия сделок и MFE/MAE — `atr14` того же OHLC (p50≈3.4);
  * quiet-ratio — Nero `ATR` (Atr.Slow) / `fractal_atr` (idx 21);
  * таргет Stage C — Nero `ATR` (p50≈3.0).
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
SCORES = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_scores.csv"
OHLC_CANDIDATES = [
    REPO_ROOT / "MT/MQL4/Files/XAUUSD_H1_OHLC.csv",
    REPO_ROOT / "DATA/XAUUSD_H1_OHLC.csv",
]

# Издержки round-trip в единицах цены (аудит К1, 2026-09-21: bare spread/slippage в
# check_oco_data давали NameError — теперь единый источник для вызова статистики и hazard-блока).
# Тот же canonical-набор что в stage_a/stage_b (модули плоские, константы не шарятся между файлами).
SPREAD_CANON = 0.4
SLIPPAGE = 0.2


def atr_missing_rate(df: pd.DataFrame, col: str = "ATR") -> float:
    if col not in df.columns:
        return 1.0
    if len(df) == 0:
        return 1.0
    # доля строк, где ATR отсутствует ИЛИ неположителен (единая маска, а не OR двух скаляров)
    return float((df[col].isna() | (df[col] <= 0)).mean())


def validate_entry_time_contract(scores: pd.DataFrame, ohlc: pd.DataFrame) -> dict:
    warnings = []
    if ohlc is None or ohlc.empty:
        warnings.append("missing_ohlc")
        return {"warnings": warnings}
    # join по времени сигнала -> следующий бар open
    missing = set(scores["time"]) - set(ohlc["time"])
    if missing:
        warnings.append("missing_ohlc_bar")
    return {"warnings": warnings, "missing_n": len(missing)}


def load_quiet_ratio(nero_path: Path = REPO_ROOT / "MT/MQL4/Files/Nero_XAUUSD.csv",
                     pre_oos_only: bool = True) -> pd.Series | None:
    """ratio = ATR_long(`ATR`, Atr.Slow) / ATR_short(`fractal_atr`, idx 21 в fractal0).

    По умолчанию возвращает только train+val_select (time <= 2023-01-01) — для ВЫБОРА x
    без подсмотра OOS. `pre_oos_only=False` возвращает полный ряд — для ПРИМЕНЕНИЯ уже
    замороженного x на val_eval. None, если источник недоступен.
    Контракт формата (проверен 2026-09-19 на реальных данных): raw Nero — 22 поля (idx 0-21,
    последнее = FractalAtr, shift отсутствует), labeled — 23 поля (shift добавлен как idx 22).
    idx 21 = fractal_atr в обеих раскладках (p50 ratio ATR/fractal_atr ≈ 0.94, NaN fractal_atr = 0;
    аудит У1: «p50=0.90» читалось как статистика самого fractal_atr — исправлено).
    Guard ниже делает сдвиг формата явной ошибкой вместо молчаливого мусора.
    """
    if not nero_path.exists():
        return None
    df = pd.read_csv(nero_path, sep=";", usecols=["time", "ATR", "fractal0"])
    df["time"] = pd.to_datetime(df["time"], format="%Y.%m.%d %H:%M")
    parts = df["fractal0"].astype(str).str.split(":")
    n_fields = parts.str.len()
    if not n_fields.isin([22, 23]).all():
        raise ValueError(f"fractal0 format contract broken: field counts {sorted(n_fields.unique())} not in {{22,23}}")
    df["fractal_atr"] = pd.to_numeric(parts.str[21], errors="coerce")
    if df["fractal_atr"].isna().mean() > 0.01:
        raise ValueError(f"fractal_atr (idx 21) NaN rate {df['fractal_atr'].isna().mean():.3f} > 0.01 — idx сдвинулся?")
    ratio = (df["ATR"] / df["fractal_atr"]).replace([np.inf, -np.inf], np.nan).dropna()
    ratio.index = df.loc[ratio.index, "time"]
    # Nero содержит дубли времени (разные события одного бара) — для lookup нужен уникальный
    # индекс (иначе Series.map → InvalidIndexError); оставляем последнее событие бара.
    ratio = ratio[~ratio.index.duplicated(keep="last")]
    if pre_oos_only:
        return ratio[ratio.index <= pd.Timestamp("2023-01-01")]
    return ratio


def compute_trigger_mfe_mae(windows: pd.DataFrame, ohlc: pd.DataFrame, d_grid=(0.5, 1.0, 1.5),
                            horizon_bars: int = 6, spread: float = 0.4, slippage: float = 0.2) -> pd.DataFrame:
    """MFE/MAE от цены ТРИГГЕРА по сработавшей ноге (в ATR). Только для статистики параметров.

    Отличие от API/signal_research.py (MFE/MAE от close[t] по стороне направленного сигнала):
    здесь вход — trigger = close[t] ± d·ATR, нога — сработавшая (high>=upper → BUY).
    Whipsaw (обе ноги в баре t+1): запись дублируется по обеим ногам с флагом whipsaw=true —
    для статистики это два условных исхода, выбор худшего делает только stage_b.
    Считать ТОЛЬКО на train+val_select (time <= 2023-01-01); вызов на val_eval запрещён
    до заморозки канонов (проверяется вызывающим кодом через max(windows.time)).
    TTL ордера = horizon_bars (amendment К7, 2026-09-21): ордер живёт бары t+1..t+H,
    срабатывает первое касание любой ноги; вторая нога снимается OCO. Касание обеих ног
    на ОДНОМ exec-баре — whipsaw (разбор в stage_b); касания на РАЗНЫХ барах — побеждает
    первое по времени (пессимизм не нужен). MFE/MAE меряются от цены триггера за H баров
    ПОСЛЕ exec-бара (entry-anchored — период удержания, согласован со stage_b timeout).
    """
    o = ohlc.copy()
    o["time"] = pd.to_datetime(o["time"])
    o = o.sort_values("time").reset_index(drop=True)
    idx = {t: i for i, t in enumerate(o["time"])}
    recs = []
    skipped = {"missing_time": 0, "missing_atr": 0, "missing_close": 0, "no_trigger_in_TTL": 0}
    for _, w in windows.iterrows():
        t = pd.to_datetime(w["time"])
        if t not in idx:
            skipped["missing_time"] += 1
            continue
        i = idx[t]
        # ATR (аудит К2): явный приоритет — колонка окна → atr14 того же OHLC (единицы
        # исполнения, согласованные со stage_b) → пропуск со счётчиком. Молчаливого nan нет.
        if "ATR" in w and pd.notna(w["ATR"]) and float(w["ATR"]) > 0:
            atr = float(w["ATR"])
        else:
            aval = o.loc[i, "atr14"] if "atr14" in o.columns else None
            if aval is None or pd.isna(aval) or float(aval) <= 0:
                skipped["missing_atr"] += 1
                continue
            atr = float(aval)
        if "close" in w and pd.notna(w["close"]):
            base = float(w["close"])
        elif "close" in o.columns and pd.notna(o.loc[i, "close"]):
            base = float(o.loc[i, "close"])
        else:
            skipped["missing_close"] += 1
            continue
        for d in d_grid:
            upper, lower = base + d * atr, base - d * atr
            # TTL-поиск exec-бара: первое касание в t+1..t+H (amendment К7)
            exec_j, hit_up, hit_dn = None, False, False
            for j in range(i + 1, min(i + 1 + horizon_bars, len(o))):
                hu, hd = o.loc[j, "high"] >= upper, o.loc[j, "low"] <= lower
                if hu or hd:
                    exec_j, hit_up, hit_dn = j, bool(hu), bool(hd)
                    break
            if exec_j is None:
                skipped["no_trigger_in_TTL"] += 1
                continue
            bar = o.loc[exec_j]
            win = o.iloc[exec_j: exec_j + horizon_bars]  # entry-anchored удержание
            if win.empty:
                continue
            sides = []
            if hit_up:
                sides.append("BUY")
            if hit_dn:
                sides.append("SELL")
            for side in sides:
                trig = upper if side == "BUY" else lower
                if side == "BUY":
                    mfe = (float(win["high"].max()) - trig) / atr
                    mae = (trig - float(win["low"].min())) / atr
                else:
                    mfe = (trig - float(win["low"].min())) / atr
                    mae = (float(win["high"].max()) - trig) / atr
                # пробой за уровень — глубина захода за триггер на exec-баре
                brk = ((float(bar["high"]) - trig) / atr) if side == "BUY" else ((trig - float(bar["low"])) / atr)
                recs.append({"time": t, "d": d, "side": side, "whipsaw": bool(hit_up and hit_dn),
                             "trigger_price": trig, "atr": atr, "exec_idx": int(exec_j),
                             "mfe_atr": mfe, "mae_atr": mae,
                             "mfe_net_win": int(mfe * atr - (spread + slippage) > 0),
                             "breakout_atr": brk})
    out = pd.DataFrame(recs)
    out.attrs["skipped"] = skipped
    return out


def _wilson_lower(k: int, n: int, z: float = 1.0) -> float:
    """Нижняя граница Wilson CI доли (z=1.0 ≈ 68%, консервативно для малой выборки)."""
    if n == 0:
        return 0.0
    p = k / n
    denom = 1 + z * z / n
    return (p + z * z / (2 * n) - z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom


def isotonic_breakout_curve(df: pd.DataFrame, k_min: float = 0.3, k_max: float = 2.0,
                            step: float = 0.1, min_share: float = 0.10) -> tuple[pd.DataFrame, float]:
    """Монотонная P(MFE_net>0 | пробой>k). d* = минимальный k где Wilson-низ >0 и доля ≥10%.

    IsotonicRegression (sklearn, уже в окружении) вместо KNN: глобальная монотонная кривая
    без метрики расстояния и без 5.6 тыс. неявных оценок per-window argmax. Побаровую
    адаптивность d (kNN) — только отдельной стадией, если глобалка жива (см. Task 6).
    """
    from sklearn.isotonic import IsotonicRegression
    ks = np.arange(k_min, k_max + 1e-9, step).round(2)
    x = df["breakout_atr"].to_numpy()
    y = df["mfe_net_win"].to_numpy()
    # Хвостовые доли P(win | breakout>k), а НЕ локальный E[y|x=k]: для выбора d нужен
    # именно хвост («пробой глубже k»). Хвостовая средняя монотонной функции монотонна,
    # поэтому сглаживаем хвостовые доли isotonic-регрессией с весами n — тест монотонности держится.
    tail_p, tail_n, tail_w = [], [], []
    for k in ks:
        m = x > k
        n, wins = int(m.sum()), int(y[m].sum())
        tail_p.append(wins / n if n else 0.0)
        tail_n.append(n)
        tail_w.append(wins)
    ir = IsotonicRegression(out_of_bounds="clip").fit(ks, np.array(tail_p),
                                                      sample_weight=np.maximum(tail_n, 1))
    rows = []
    n_total = len(df)
    for k, tp, n, wins in zip(ks, tail_p, tail_n, tail_w):
        rows.append({"k": float(k), "p_win": float(ir.predict([k])[0]),
                     "p_win_raw": float(tp),
                     "share": n / n_total if n_total else 0.0,
                     "n": n, "wilson_low": _wilson_lower(wins, n)})
    curve = pd.DataFrame(rows)
    cand = curve[(curve["wilson_low"] > 0) & (curve["share"] >= min_share)]
    d_star = float(cand["k"].min()) if not cand.empty else float(ks[len(ks) // 2])
    return curve, d_star


def hazard_continuation_curve(df: pd.DataFrame, bars: list[int] | None = None,
                              floor: float = 0.10) -> dict:
    """Hazard продолжения: доля сделок с благоприятным движением через n баров.

    Вход df: колонки bars_held, continued (1/0). Выход timeout = первый бар где hazard <10%.
    Nonparametric (доли), без оценивания плотностей/энтропий: та же интуиция «движение
    иссякло», но реализуемо на сотнях сделок. Цензура таймаута учтена конструкцией:
    continued=0 включает и разворот, и незавершение — консервативно для timeout.
    """
    bars = bars or [1, 2, 3, 6]
    hz = []
    for b in bars:
        sub = df[df["bars_held"] == b]["continued"]
        hz.append(float(sub.mean()) if len(sub) else 0.0)
    timeout = next((b for b, h in zip(bars, hz) if h < floor), bars[-1])
    return {"bars": bars, "hazard": hz, "timeout_bars": int(timeout)}


def summarize_exit_stats(df: pd.DataFrame) -> dict:
    """SL/TP из распределения ПОБЕДИТЕЛЕЙ (mfe_net_win==1), замер от триггера, в ATR.

    BestPractice (Van Tharp): SL = q90 MAE победителей — 90% будущих победителей такой
    откат переживают (знак исправлен: низкий перцентиль 10–25% выбил бы 75–90% сделок).
    TP = медиана MFE победителей. Считать только на train+val_select.
    """
    w = df[df["mfe_net_win"] == 1]
    if w.empty:
        return {"SL_atr": 1.5, "TP_atr": 2.0, "n_winners": 0, "status": "NO_WINNERS_FALLBACK"}
    return {"SL_atr": float(w["mae_atr"].quantile(0.90)),
            "TP_atr": float(w["mfe_atr"].median()),
            "n_winners": int(len(w)), "status": "OK"}


def check_oco_data() -> dict:
    scores = pd.read_csv(SCORES, parse_dates=["time"])
    cov = {}
    for split in ["train", "val_select", "val_eval", "low_n_disclosure"]:
        sub = scores[scores["split"] == split]
        cov[split] = {"total_n": int(len(sub)), "selected_n": int((sub["selected"] == True).sum())}
    # дневной топ-5% покрытие
    scores["date"] = pd.to_datetime(scores["time"]).dt.date
    daily_cov = {}
    for date, grp in scores.groupby("date"):
        n = len(grp)
        # Порог n>=20 исправлен ДО первого прогона (документированное решение 2026-09-19):
        # в scores.csv медиана 10 строк/сутки, max 16 (val_eval), дней с n>=20 нет ни в одном
        # split кроме train (33 из 3835) — порог 20 обнулял дневную ветку. n>=10 покрывает
        # 452 из 636 дней val_eval.
        k = max(1, int(math.ceil(0.05 * n))) if n >= 10 else 0
        daily_cov[str(date)] = {"n": n, "k": k}
    # найти первый существующий OHLC
    ohlc_path = next((p for p in OHLC_CANDIDATES if p.exists()), None)
    res = {"coverage": cov, "daily_top5_sample": {"dates": len(daily_cov), "avg_k": float(sum(v["k"] for v in daily_cov.values()) / len(daily_cov)) if daily_cov else 0}, "ohlc_path": str(ohlc_path) if ohlc_path else None}
    if ohlc_path:
        # XAUUSD-экспорты MT идут с разделителем ';'; time парсится в datetime,
        # чтобы ключи join совпадали с `scores` (иначе object vs datetime64 → join даёт ноль совпадений).
        ohlc = pd.read_csv(ohlc_path, sep=";", parse_dates=["time"])
        res["ohlc_rows"] = int(len(ohlc))
        # «Затишье»: ratio = ATR_long / ATR_short. Источник зафиксирован — Nero_XAUUSD.csv:
        #   ATR_long = `ATR` (Atr.Slow), ATR_short = `fractal_atr` (idx 21 в fractal0)
        #   (docs/dataset_description.md:21,72 — строка 21: ATR=Atr.Slow; строка 72: fractal_atr idx 21).
        #   В `XAUUSD_*_OHLC.csv` этих колонок нет (есть atr14).
        # Распределение строится только на train+val_select (time <= 2023-01-01), чтобы не подсматривать OOS.
        # Ветка не пропускается молча: статус пишется в data_check.json.
        ratio = load_quiet_ratio()
        if ratio is None or ratio.empty:
            res["quiet_status"] = "SOURCE_MISSING_NERO"
        else:
            # x_grid исправлена ДО первого прогона (документированное решение 2026-09-19, PnL не просматривался):
            # старая сетка {1.5,2.0,2.5,3.0} на реальном pre-OOS распределении (N=53821, p50=0.94, p95=1.38,
            # p99=1.65) давала доли 2.1%/0.3%/0.2%/0.02% — вне полосы 5-20%, ветка была мертва до запуска.
            # Новая сетка: доли 17.0%/13.0%/9.5%/7.5% (все в полосе).
            x_grid = [1.15, 1.2, 1.25, 1.3]
            total = cov.get("val_eval", {}).get("total_n", 6646)
            res["quiet_stats"] = {str(x): {"share_pre_oos": float((ratio > x).mean()),
                                           "N_val_eval_est": int(round((ratio > x).mean() * total))}
                                  for x in x_grid}
            # x фиксируется по доле на pre-OOS; N_val_eval — прогноз достаточности, не критерий отбора на val_eval
            candidates = [x for x in x_grid if 0.05 <= (ratio > x).mean() <= 0.20
                          and (ratio > x).mean() * total >= 100]
            res["quiet_recommended_x"] = min(candidates, key=lambda x: abs((ratio > x).mean() - 0.10)) if candidates else None
            res["quiet_status"] = "OK" if candidates else "DIAGNOSTIC_ONLY"
        # --- статистика параметров для канонов Task 4: ТОЛЬКО train+val_select, time<=2023-01-01 ---
        # ATR/close джойнятся ЯВНО из того же OHLC (atr14/close по time) до вызова —
        # scores.csv их не содержит (аудит В3). Единицы статистики = единицы исполнения (У6).
        # entry_match_rate — метрика preflight 07-02 (аудит В4). Duplicate-метрика — НЕ
        # time_position_mismatches из 07-02 (там семантика: source_row_idx↔time alignment,
        # analyze_regression_updn_already_moved_audit.py:266-280); дубли time в scores.csv —
        # легитимные разные фрактальные события одного бара (3557 шт., измерено 2026-09-21;
        # A3: «duplicate timestamps ... разные события одного бара») — гейт только на OHLC.
        sel_all = scores[scores["selected"] == True]
        res["entry_match_rate"] = float(sel_all["time"].isin(ohlc["time"]).mean()) if len(sel_all) else 0.0
        res["duplicate_time_keys"] = {"ohlc": int(ohlc["time"].duplicated().sum()),
                                      "scores": int(scores["time"].duplicated().sum())}
        overall_missing = set(scores["time"]) - set(ohlc["time"])
        res["warnings"] = []
        if overall_missing:
            # 141 бар scores отсутствует в H1-экспорте (измерено 2026-09-21, все selected покрыты);
            # разные барные срезы источников — раскрытие для Limitations отчёта.
            res["warnings"].append(f"overall_missing_ohlc_bars={len(overall_missing)}")
        past = scores[(scores["split"].isin(["train", "val_select"])) & (scores["selected"] == True)]
        past = past[past["time"] <= pd.Timestamp("2023-01-01")]
        if ohlc_path is None or past.empty:
            res["param_stats_status"] = "SKIPPED_NO_PAST"
        else:
            ohlc_small = ohlc[["time", "close", "atr14"]].copy()
            ohlc_small["time"] = pd.to_datetime(ohlc_small["time"])
            past_j = past[["time"]].merge(ohlc_small, on="time", how="left").rename(
                columns={"close": "close", "atr14": "ATR"})
            mm = compute_trigger_mfe_mae(past_j, ohlc, d_grid=(0.5, 1.0, 1.5), horizon_bars=6,
                                         spread=SPREAD_CANON, slippage=SLIPPAGE)
            mm_skipped = getattr(mm, "attrs", {}).get("skipped", {})
            if mm.empty:
                # Аудит К2: пустая статистика — громкий ABORT, а не молчаливые константы.
                res["param_stats_status"] = "ABORT_NO_TRIGGERS"
                res["param_stats_skipped"] = mm_skipped
                return res
            mm_nw = mm[~mm["whipsaw"]]  # isotonic/SL/TP — по чистым срабатываниям; whipsaw отдельно
            curve, d_star = isotonic_breakout_curve(mm_nw)
            exits = summarize_exit_stats(mm_nw)
            # hazard entry-anchored: continued_b по close[exec+b] vs триггера net издержек
            ohlc_t = ohlc.copy()
            ohlc_t["time"] = pd.to_datetime(ohlc_t["time"])
            ohlc_t = ohlc_t.sort_values("time").reset_index(drop=True)
            hz_recs = []
            for _, r in mm_nw.iterrows():
                e = int(r["exec_idx"])
                trig = float(r["trigger_price"])
                for b in (1, 2, 3, 6):
                    if e + b >= len(ohlc_t):
                        continue
                    c = float(ohlc_t.loc[e + b, "close"])
                    fav = (c - trig) if r["side"] == "BUY" else (trig - c)
                    hz_recs.append({"bars_held": b,
                                    "continued": int(fav - (SPREAD_CANON + SLIPPAGE) > 0)})
            hz = hazard_continuation_curve(pd.DataFrame(hz_recs)) if hz_recs else \
                {"bars": [1, 2, 3, 6], "hazard": [], "timeout_bars": 6}
            out_dir = REPO_ROOT / "DATA/oco_straddle"
            out_dir.mkdir(parents=True, exist_ok=True)
            mm.to_csv(out_dir / "mfe_mae.csv", index=False)
            curve.to_csv(out_dir / "isotonic.csv", index=False)
            (out_dir / "hazard.json").write_text(json.dumps(hz, indent=2), encoding="utf-8")
            res["param_stats"] = {"n_triggered": int(len(mm)), "n_clean": int(len(mm_nw)),
                                  "d_star": d_star, "exits": exits, "hazard": hz,
                                  "skipped": mm_skipped}
            res["param_stats_status"] = "OK" if exits.get("status") == "OK" else "DIAGNOSTIC_ONLY"
    return res


if __name__ == "__main__":
    out = REPO_ROOT / "DATA/oco_straddle/data_check.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(check_oco_data(), indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"WROTE {out}")
