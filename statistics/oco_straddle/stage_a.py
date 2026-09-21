"""Task 3 (idea-02): Ступень A — already-moved диагностика и идеализированный
payoff-«потолок» OCO-стрэддла.

Ступень A — предрегистрированный бинарный ROOM/NO_ROOM gate (не oracle-выбор зон и не
подбор параметров): медианная already-доля ≥0.5 ИЛИ медианный payoff_net ≤0 при всех d
означает NO_ROOM («прибыли негде взяться даже в oracle-потолке»). Иначе ROOM → Stage B.
Payoff идеализированный: берётся максимум из long/short excursion, т.е. это оптимистичный
потолок (знак будущего движения известен), издержки вычитаются как spread+slippage (0.6) —
раскрытие U8: протокол брэйншторма предписывал 2×спред.
"""
from __future__ import annotations
import math
import pandas as pd, numpy as np

D_GRID = (0.5, 1.0, 1.5)
SPREAD_CANON = 0.4
SLIPPAGE = 0.2
SPREAD_STRESS = 0.8  # не для перебора версий, а для проверки прочности после выбора (см. Task 6)
CORRIDOR_N = 20


def idealized_payoff_for_row(row: dict, window: pd.DataFrame, d: float,
                             spread: float = SPREAD_CANON, slippage: float = SLIPPAGE) -> dict:
    """Идеализированный payoff при размещении от close[t]: берём ЛУЧШУЮ сторону."""
    entry = float(row["entry"])
    atr = float(row["ATR"])
    upper = entry + d * atr
    lower = entry - d * atr
    max_high = float(window["high"].max())
    min_low = float(window["low"].min())
    long_excursion = max(0.0, max_high - upper)
    short_excursion = max(0.0, lower - min_low)
    gross = max(long_excursion, short_excursion)
    net = gross - spread - slippage
    return {"d": d, "payoff_gross": gross, "payoff_net": net,
            "long_excursion": long_excursion, "short_excursion": short_excursion}


def idealized_payoff_placement(row: dict, window: pd.DataFrame, d: float,
                               placement: str = "close",
                               spread: float = SPREAD_CANON, slippage: float = SLIPPAGE) -> dict:
    """Идеализированный payoff с разрезом размещения `close | corridor`.

    close    — уровни `close[t] ± d·ATR`;
    corridor — уровни `corridor_high[t] + d·ATR` (BUY) и `corridor_low[t] - d·ATR` (SELL),
               где corridor = max high / min low за N=20 баров до t (поля row).
    """
    atr = float(row["ATR"])
    if placement == "close":
        upper = float(row["entry"]) + d * atr
        lower = float(row["entry"]) - d * atr
    elif placement == "corridor":
        upper = float(row["corridor_high"]) + d * atr
        lower = float(row["corridor_low"]) - d * atr
    else:
        raise ValueError(f"unknown placement {placement!r}")
    max_high = float(window["high"].max())
    min_low = float(window["low"].min())
    long_excursion = max(0.0, max_high - upper)
    short_excursion = max(0.0, lower - min_low)
    gross = max(long_excursion, short_excursion)
    net = gross - spread - slippage
    return {"d": d, "placement": placement, "payoff_gross": gross, "payoff_net": net,
            "long_excursion": long_excursion, "short_excursion": short_excursion}


def attach_already_moved_share(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    # actual ≤ 0 → NaN (контракт B2): экстремум окна не превысил reference_price
    out["already_up_share"] = out["already_up"] / out["actual_up"].where(out["actual_up"] > 0)
    out["already_dn_share"] = out["already_dn"] / out["actual_dn"].where(out["actual_dn"] > 0)
    out["max_already_share"] = out[["already_up_share", "already_dn_share"]].max(axis=1)
    out["share_already_abs_over_50pct"] = out["max_already_share"] >= 0.5
    out["share_already_abs_over_100pct"] = out["max_already_share"] >= 1.0
    return out


def compute_already_moved(rows: pd.DataFrame, ohlc: pd.DataFrame, fractal_prices=None,
                          horizons=(3, 6)) -> pd.DataFrame:
    """already_* — от fractal0_price до close[t]; actual_* — полная амплитуда от fractal0_price
    до экстремумов H баров после t.

    fractal_prices: dict[time, price], DataFrame с колонками time/price, либо None — тогда
    берётся колонка `fractal0_price` самой строки окна (точная привязка по split_row_id,
    если время не уникально). Если для окна нет fractal0_price — строка помечается
    already_missing и исключается из медианы (disclosure).
    """
    o = ohlc.copy()
    o["time"] = pd.to_datetime(o["time"])
    o = o.sort_values("time").reset_index(drop=True)
    idx = {t: i for i, t in enumerate(o["time"])}
    fp = None
    if fractal_prices is not None:
        fp = fractal_prices if isinstance(fractal_prices, dict) else dict(
            zip(pd.to_datetime(fractal_prices["time"]), fractal_prices["price"]))
    recs = []
    for _, row in rows.iterrows():
        t = pd.to_datetime(row["time"])
        if t not in idx:
            continue
        i = idx[t]
        if fp is not None:
            ref = fp.get(t)
        else:
            ref = row.get("fractal0_price")
        missing = ref is None or pd.isna(ref)
        base = {"time": t, "decision_price": float(o.loc[i, "close"]),
                "reference_price": ref, "already_missing": bool(missing)}
        if missing:
            recs.append(base)
            continue
        ref, dp = float(ref), float(o.loc[i, "close"])
        for h in horizons:
            win = o.iloc[i + 1: i + 1 + h]
            if win.empty:
                continue
            recs.append({**base, "horizon": h,
                         "already_up": max(0.0, dp - ref), "already_dn": max(0.0, ref - dp),
                         # знаменатель — полная амплитуда от фрактала (B2, подтверждено 2026-09-19)
                         "actual_up": float(win["high"].max()) - ref,
                         "actual_dn": ref - float(win["low"].min())})
    out = pd.DataFrame(recs)
    if out.empty:
        return out
    return attach_already_moved_share(out[~out["already_missing"]].copy())


def compute_daily_top5_windows(scores_df: pd.DataFrame, min_n: int = 10,
                               frac: float = 0.05) -> pd.DataFrame:
    """Дневной топ-5%: в каждых календарных сутках берётся ceil(frac·N) лучших по `score`.

    Сутки с N < min_n пропускаются (порог 10 зафиксирован до первого прогона: в scores.csv
    медиана 10 строк/сутки, max 16 в val_eval; порог 20 обнулял ветку). Возвращает строки
    с теми же колонками, что источник, отсортированные по time.
    """
    df = scores_df.copy()
    df["time"] = pd.to_datetime(df["time"])
    df["date"] = df["time"].dt.date
    parts = []
    for _, grp in df.groupby("date"):
        n = len(grp)
        if n < min_n:
            continue
        k = max(1, int(math.ceil(frac * n)))
        parts.append(grp.nlargest(k, "score"))
    if not parts:
        return df.iloc[0:0].drop(columns=["date"]).copy()
    out = pd.concat(parts).sort_values("time").reset_index(drop=True)
    return out.drop(columns=["date"])


def compute_quiet_windows(scores_df: pd.DataFrame, ratio: pd.Series, x: float) -> pd.DataFrame:
    """Семья «затишья»: окна, где ratio = ATR_long / ATR_short > x.

    `ratio` — Series с индексом-временем (см. check_data.load_quiet_ratio, строится только
    на train+val_select). Окна без значения ratio исключаются.
    """
    df = scores_df.copy()
    df["time"] = pd.to_datetime(df["time"])
    r = ratio.copy()
    r.index = pd.to_datetime(r.index)
    r = r[~r.index.duplicated(keep="last")]
    df["quiet_ratio"] = df["time"].map(r)
    out = df[df["quiet_ratio"] > x].sort_values("time").reset_index(drop=True)
    return out


def summarize_stage_a(df: pd.DataFrame) -> dict:
    """Медианы already-доли и payoff по каждому d (и placement, если колонки есть)."""
    res = {
        "n_windows": int(len(df)),
        "median_already_up_share": float(df["already_up_share"].median()) if "already_up_share" in df else None,
        "median_already_dn_share": float(df["already_dn_share"].median()) if "already_dn_share" in df else None,
        "median_already_share": float(df["max_already_share"].median()) if "max_already_share" in df else None,
        "share_already_abs_over_50pct": float(df["share_already_abs_over_50pct"].mean()) if "share_already_abs_over_50pct" in df else None,
        "share_already_abs_over_100pct": float(df["share_already_abs_over_100pct"].mean()) if "share_already_abs_over_100pct" in df else None,
    }
    for col in df.columns:
        if col.startswith("payoff_net_") or col.startswith("payoff_gross_"):
            res[f"median_{col}"] = float(df[col].median())
    return res


def stage_a_kill(metrics: dict, already_threshold: float = 0.5) -> tuple[bool, list[str]]:
    reasons = []
    med = metrics.get("median_already_share")
    if med is not None and med >= already_threshold:
        reasons.append(f"median already-moved share {med:.3f} >= {already_threshold}")
    # payoff ≤0 на всех d — убивает обе стрэддл-идеи сразу (best_ideas.md:47)
    payoff_keys = [k for k in metrics if k.startswith("median_payoff_net_d")]
    if payoff_keys and all(metrics[k] <= 0 for k in payoff_keys):
        reasons.append(f"median payoff_net ≤0 on all d {payoff_keys}")
    # Предрегистрированы ровно два критерия Stage A (best_ideas.md §2 и exit_decisions):
    # медианная already-доля ≥0.5 и payoff_net ≤0 при всех d. Наблюдённое в 2.11/07-02
    # число 0.5729 — результат на другой популяции (все строки, не top-5% окна), не порог.
    return (len(reasons) > 0, reasons)
