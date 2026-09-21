"""Task 5 (idea-02): оркестратор OCO-стрэддла — собирает артефакты Stage A/B/C/D.

`statistics/` конфликтует со stdlib-модулем `statistics`, поэтому пакетные импорты
`statistics.oco_straddle.*` невозможны; используем плоские импорты того же каталога
(как в statistics/pair_spread/run_pair_spread.py): sys.path.insert + from module import ...
"""
from __future__ import annotations
import argparse, dataclasses, json, sys
from pathlib import Path
import numpy as np
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = REPO_ROOT / "DATA/oco_straddle"
OHLC_PATH = REPO_ROOT / "MT/MQL4/Files/XAUUSD_H1_OHLC.csv"
SCORES_PATH = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_scores.csv"

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(REPO_ROOT))  # frozen_loader импортирует ML.baseline.*

ALLOWED_MAX_VERDICT = "RESEARCH_ONLY"
_SOURCE_SPLITS_CACHE: dict | None = None


def _load_ohlc() -> pd.DataFrame:
    df = pd.read_csv(OHLC_PATH, sep=";", parse_dates=["time"])
    return df.sort_values("time").reset_index(drop=True)


def _load_source_splits() -> dict:
    """Source splits (index == split_row_id) для fractal0-цен/признаков. Кэшируется."""
    global _SOURCE_SPLITS_CACHE
    if _SOURCE_SPLITS_CACHE is None:
        from ML.baseline import benchmark_entry_based_amplitude_movement as amplitude
        _SOURCE_SPLITS_CACHE = amplitude.load_entry_based_splits()
    return _SOURCE_SPLITS_CACHE


def _parse_fractal0(series: pd.Series) -> dict:
    parts = series.astype(str).str.split(":")

    def col(i: int) -> pd.Series:
        return pd.to_numeric(parts.str[i], errors="coerce")

    return {"price": col(1), "pwrsum0": col(8), "cnt0": col(9), "fractal_atr": col(21)}


def _join_ohlc(df: pd.DataFrame, ohlc: pd.DataFrame) -> pd.DataFrame:
    o = ohlc[["time", "close", "atr14"]].rename(columns={"atr14": "ATR"})
    out = df.copy()
    out["time"] = pd.to_datetime(out["time"])
    out = out.merge(o, on="time", how="left")
    return out


# --------------------------------------------------------------------------------------
# Stage A
# --------------------------------------------------------------------------------------
def run_stage_a(output_json: Path, output_rows: Path, source_splits: dict | None = None) -> dict:
    import frozen_loader
    import stage_a

    ohlc = _load_ohlc()
    src = (source_splits or _load_source_splits())["val_eval"]
    parsed = _parse_fractal0(src["fractal0"])
    src_prices = pd.DataFrame({"fractal0_price": parsed["price"].to_numpy()}, index=src.index)

    sel = frozen_loader.load_selected_windows(split_filter="val_eval")
    sel = sel.merge(src_prices, left_on="split_row_id", right_index=True, how="left")
    n_windows = int(len(sel))
    n_missing_fractal = int(sel["fractal0_price"].isna().sum())

    already = stage_a.compute_already_moved(sel, ohlc, fractal_prices=None, horizons=(3, 6))
    already_by_h = {}
    for h in (3, 6):
        sub = already[already["horizon"] == h] if "horizon" in already.columns else already.iloc[0:0]
        already_by_h[str(h)] = stage_a.summarize_stage_a(sub) if len(sub) else {"n_windows": 0}

    # idealized payoff per window × horizon × d × placement
    ohlc_idx = {t: i for i, t in enumerate(ohlc["time"])}
    recs = []
    for _, w in sel.iterrows():
        t = pd.to_datetime(w["time"])
        if t not in ohlc_idx:
            continue
        i = ohlc_idx[t]
        atr = ohlc.loc[i, "atr14"]
        if pd.isna(atr) or float(atr) <= 0:
            continue
        entry = float(ohlc.loc[i, "close"])
        lo = max(0, i - stage_a.CORRIDOR_N + 1)
        ch = float(ohlc.loc[lo:i, "high"].max())
        cl = float(ohlc.loc[lo:i, "low"].min())
        row = {"entry": entry, "ATR": float(atr), "corridor_high": ch, "corridor_low": cl}
        rec = {"time": t, "split_row_id": int(w["split_row_id"]),
               "fractal0_price": float(w["fractal0_price"]) if pd.notna(w["fractal0_price"]) else np.nan}
        for h in (3, 6):
            win = ohlc.iloc[i + 1: i + 1 + h]
            if win.empty:
                continue
            for d in stage_a.D_GRID:
                pc = stage_a.idealized_payoff_for_row(row, win, d)
                pco = stage_a.idealized_payoff_placement(row, win, d, placement="corridor")
                key = f"d{str(d).replace('.', '_')}_h{h}"
                rec[f"payoff_gross_{key}_close"] = pc["payoff_gross"]
                rec[f"payoff_net_{key}_close"] = pc["payoff_net"]
                rec[f"payoff_gross_{key}_corridor"] = pco["payoff_gross"]
                rec[f"payoff_net_{key}_corridor"] = pco["payoff_net"]
        recs.append(rec)
    rows_df = pd.DataFrame(recs)

    # metrics для kill: primary H3 already-доля + все median payoff_net по (d, placement, h)
    metrics = {"median_already_share": already_by_h["3"].get("median_already_share")}
    payoff_medians = {}
    for col in rows_df.columns:
        if col.startswith("payoff_net_") or col.startswith("payoff_gross_"):
            med = float(rows_df[col].median()) if len(rows_df) else None
            metrics[f"median_{col}"] = med
            payoff_medians[col] = med
    killed, reasons = stage_a.stage_a_kill(metrics)

    summary = {
        "stage_a_kill": bool(killed),
        "verdict": "NO_ROOM" if killed else "ROOM",
        "kill_reasons": reasons,
        "d_grid": list(stage_a.D_GRID),
        "horizons": [3, 6],
        "n_windows": n_windows,
        "n_payoff_rows": int(len(rows_df)),
        "n_already_missing": n_missing_fractal,
        "already": already_by_h,
        "payoff_median_net": {k: v for k, v in payoff_medians.items() if k.startswith("payoff_net_")},
        "spread_canon": stage_a.SPREAD_CANON,
        "slippage": stage_a.SLIPPAGE,
        "split": "val_eval",
        "allowed_max_verdict": ALLOWED_MAX_VERDICT,
        "forbidden_interpretations": ["прибыльно", "готово", "live-ready"],
    }
    output_json.parent.mkdir(parents=True, exist_ok=True)
    output_json.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
    output_rows.parent.mkdir(parents=True, exist_ok=True)
    if len(rows_df):
        rows_df.to_csv(output_rows, index=False)
    else:
        output_rows.write_text("", encoding="utf-8")
    return summary


# --------------------------------------------------------------------------------------
# Stage B
# --------------------------------------------------------------------------------------
def _build_canonicals() -> list[dict]:
    dc = json.loads((OUT_DIR / "data_check.json").read_text(encoding="utf-8"))
    stats = dict(dc.get("param_stats") or {})
    stats["param_stats_status"] = dc.get("param_stats_status")
    import stage_b
    canonicals = stage_b.select_canonical_params(stats)
    payload = {"canonicals": canonicals, "frozen_before_pnl": True,
               "created_from": "DATA/oco_straddle/data_check.json",
               "param_stats_status": stats["param_stats_status"]}
    (OUT_DIR / "canonical.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
    return canonicals


def _val_eval_families(ohlc: pd.DataFrame) -> dict:
    import frozen_loader
    import stage_a
    import check_data

    scores = pd.read_csv(SCORES_PATH, parse_dates=["time"])
    ve = scores[scores["split"] == "val_eval"].copy()
    fams = {}
    sel = frozen_loader.load_selected_windows(split_filter="val_eval")
    fams["global"] = _join_ohlc(sel[["time", "score"]], ohlc)
    daily = stage_a.compute_daily_top5_windows(ve)
    fams["daily"] = _join_ohlc(daily[["time", "score"]], ohlc)
    dc = json.loads((OUT_DIR / "data_check.json").read_text(encoding="utf-8"))
    x = dc.get("quiet_recommended_x")
    # x выбран на pre-OOS (data_check), здесь применяем уже замороженный x на val_eval
    ratio = check_data.load_quiet_ratio(pre_oos_only=False)
    if ratio is not None and x is not None:
        quiet = stage_a.compute_quiet_windows(ve, ratio, float(x))
        if len(quiet):
            fams["quiet"] = _join_ohlc(quiet[["time", "score"]], ohlc)
    return fams


def _n_months(trades) -> int:
    if not trades:
        return 0
    months = {(t.entry_time.year, t.entry_time.month) for t in trades}
    return len(months)


def _run_summary(trades, spread: float) -> dict:
    import stage_b
    pnls = [t.pnl_net for t in trades]
    yb = stage_b.yearly_breakdown(trades)
    return {
        "n_trades": int(len(trades)),
        "n_months": _n_months(trades),
        "pf_gross": stage_b.profit_factor([t.pnl_gross for t in trades]),
        "pf_net": stage_b.profit_factor(pnls),
        "bs_p05_net": stage_b.stationary_bootstrap_ci(pnls, expected_block=5, n_resamples=2000, seed=0) if pnls else 0.0,
        "yearly_pf": {str(r["year"]): r["pf"] for r in yb},
        "yearly": yb,
        "effective_profit_years": stage_b.effective_profit_years(yb),
        "ambiguous_same_bar_rate": stage_b.run_oco_backtest.last_diagnostics.get("ambiguous_same_bar_rate", 0.0),
        "skipped": dict(stage_b.run_oco_backtest.last_skipped),
        "spread": spread,
        "mean_pnl_net": float(np.mean(pnls)) if pnls else 0.0,
    }


def run_stage_b_if_passed(stage_a_json: Path, output_json: Path,
                          source_splits: dict | None = None) -> dict:
    import stage_a, stage_b

    if not Path(stage_a_json).exists():
        result = {"status": "MISSING_STAGE_A"}
        Path(output_json).parent.mkdir(parents=True, exist_ok=True)
        Path(output_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
        return result
    gate = json.loads(Path(stage_a_json).read_text(encoding="utf-8"))
    if gate.get("stage_a_kill"):
        result = {"status": "SKIPPED_STAGE_A_KILL", "stage_a_verdict": gate.get("verdict"),
                  "reasons": gate.get("kill_reasons", [])}
        Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        return result

    dc_path = OUT_DIR / "data_check.json"
    if not dc_path.exists() or json.loads(dc_path.read_text(encoding="utf-8")).get("param_stats_status") != "OK":
        result = {"status": "BLOCKED_NO_STATS"}
        Path(output_json).write_text(json.dumps(result, indent=2), encoding="utf-8")
        return result

    canon_path = OUT_DIR / "canonical.json"
    if canon_path.exists():
        canonicals = json.loads(canon_path.read_text(encoding="utf-8"))["canonicals"]
    else:
        canonicals = _build_canonicals()

    ohlc = _load_ohlc()
    fams = _val_eval_families(ohlc)
    runs = []
    best = None
    best_trades = None
    best_meta = None
    for canon in canonicals:
        for placement in ("close", "corridor"):
            for fam_name, windows in fams.items():
                trades = stage_b.run_oco_backtest(
                    windows, ohlc, d=canon["d"], spread=stage_b.SPREAD_CANON, slippage=stage_b.SLIPPAGE,
                    horizon_bars=int(canon["timeout_bars"]), placement=placement,
                    exit_mode="fixed_SL_TP", sl_atr=canon["sl_atr"], tp_atr=canon["tp_atr"],
                    one_position=True)
                summ = _run_summary(trades, stage_b.SPREAD_CANON)
                summ.update({"d": canon["d"], "sl_atr": canon["sl_atr"], "tp_atr": canon["tp_atr"],
                             "timeout_bars": canon["timeout_bars"], "placement": placement, "family": fam_name})
                runs.append(summ)
                if len(trades) >= 1 and (best is None or summ["pf_net"] > best["pf_net"]):
                    best, best_trades, best_meta = summ, trades, (canon, placement, fam_name)

    result: dict = {
        "status": "READY",
        "canonicals": canonicals,
        "n_families": list(fams.keys()),
        "runs": runs,
        "allowed_max_verdict": ALLOWED_MAX_VERDICT,
    }
    if best is None:
        result.update({"verdict": "BELOW_BAR", "reason": "no trades"})
        Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        return result

    canon, placement, fam_name = best_meta
    # stress spread 0.8 — проверка прочности выбранного канона, не перебор
    stress = stage_b.run_oco_backtest(
        fams[fam_name], ohlc, d=canon["d"], spread=stage_b.SPREAD_STRESS, slippage=stage_b.SLIPPAGE,
        horizon_bars=int(canon["timeout_bars"]), placement=placement, exit_mode="fixed_SL_TP",
        sl_atr=canon["sl_atr"], tp_atr=canon["tp_atr"], one_position=True)
    stress_summ = _run_summary(stress, stage_b.SPREAD_STRESS)
    # baseline: та же геометрия без фильтра (все окна val_eval), timeout_only
    scores = pd.read_csv(SCORES_PATH, parse_dates=["time"])
    all_ve = _join_ohlc(scores[scores["split"] == "val_eval"][["time"]], ohlc)
    baseline_trades = stage_b.run_oco_backtest(
        all_ve, ohlc, d=canon["d"], spread=stage_b.SPREAD_CANON, slippage=stage_b.SLIPPAGE,
        horizon_bars=int(canon["timeout_bars"]), placement=placement, exit_mode="fixed_H",
        one_position=True)
    baseline = stage_b.compare_vs_baseline(best_trades, baseline_trades)

    n_years = len(best["yearly"])
    epy_gate = max(1.5, 0.6 * n_years)
    candidate = (best["pf_net"] >= 1.3 and best["bs_p05_net"] > 1.0 and best["n_trades"] >= 100
                 and best["effective_profit_years"] >= epy_gate and best["n_months"] >= 3)
    result.update({
        "best": best, "stress": stress_summ, "baseline": baseline,
        "verdict": "CANDIDATE" if candidate else "BELOW_BAR",
        "epy_gate": epy_gate, "n_years": n_years,
        "best_config": {"d": canon["d"], "sl_atr": canon["sl_atr"], "tp_atr": canon["tp_atr"],
                        "timeout_bars": canon["timeout_bars"], "placement": placement, "family": fam_name},
    })
    Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    pd.DataFrame([dataclasses.asdict(t) for t in best_trades]).to_csv(OUT_DIR / "stage_b_trades.csv", index=False)
    bars = stage_b.export_trade_bars(best_trades, ohlc)
    bars.to_csv(OUT_DIR / "stage_b_bars.csv", index=False)
    return result


# --------------------------------------------------------------------------------------
# Stage C
# --------------------------------------------------------------------------------------
def _stage_c_frame(source_splits: dict) -> pd.DataFrame:
    scores = pd.read_csv(SCORES_PATH)
    parts = []
    for split in ("train", "val_select", "val_eval"):
        src = source_splits[split]
        parsed = _parse_fractal0(src["fractal0"])
        d = pd.DataFrame({
            "time": pd.to_datetime(src["time"]),
            "ATR": pd.to_numeric(src["ATR"], errors="coerce"),
            "fractal_atr": parsed["fractal_atr"].to_numpy(),
            "pwrsum0": parsed["pwrsum0"].to_numpy(),
            "cnt0": parsed["cnt0"].to_numpy(),
            "split": split,
        })
        d["split_row_id"] = np.arange(len(d))
        s = scores[scores["split"] == split][["split_row_id", "score", "entry_movement_3"]]
        parts.append(d.merge(s, on="split_row_id", how="inner"))
    df = pd.concat(parts, ignore_index=True)
    df["atr_ratio"] = np.log(df["fractal_atr"] / df["ATR"].where(df["ATR"] > 0))
    hour = df["time"].dt.hour
    df["sin_hour"] = np.sin(2 * np.pi * hour / 24)
    df["cos_hour"] = np.cos(2 * np.pi * hour / 24)
    df["weekday"] = df["time"].dt.weekday
    return df


def run_stage_c(output_json: Path, source_splits: dict | None = None) -> dict:
    import stage_b, stage_c
    from sklearn.metrics import roc_auc_score

    src = source_splits or _load_source_splits()
    df = _stage_c_frame(src)
    df["target"] = stage_c.build_target(df)
    fit_df, ev_df = stage_c.split_fit_eval(df)
    res = stage_c.fit_entry_calibrator(fit_df)
    model, base_model = res["model"], res["base_model"]
    ev = ev_df.dropna(subset=stage_c.ENTRY_FEATURES + ["target"]).copy()
    auc_meta_oos = float(roc_auc_score(ev["target"], model.predict_proba(ev[stage_c.ENTRY_FEATURES])[:, 1]))
    auc_base_oos = float(roc_auc_score(ev["target"], base_model.predict_proba(ev[stage_c.HOUR_ATR_FEATURES])[:, 1]))
    delta = auc_meta_oos - auc_base_oos

    fit_clean = fit_df.dropna(subset=stage_c.ENTRY_FEATURES + ["target"])
    p_train = model.predict_proba(fit_clean[stage_c.ENTRY_FEATURES])[:, 1]
    cutoff = stage_c.frozen_cutoff(pd.Series(p_train), duty=0.05)

    ohlc = _load_ohlc()
    ve = df[df["split"] == "val_eval"].dropna(subset=stage_c.ENTRY_FEATURES).copy()
    ve["p"] = model.predict_proba(ve[stage_c.ENTRY_FEATURES])[:, 1]
    c_windows = ve[ve["p"] >= cutoff].copy()
    c_windows = _join_ohlc(c_windows[["time"]], ohlc)
    n_val_eval = int(len(c_windows))

    best_cfg = json.loads((OUT_DIR / "stage_b.json").read_text(encoding="utf-8")).get("best_config", {})
    downstream_pf = None
    frozen_pf = None
    if best_cfg and n_val_eval > 0:
        trades = stage_b.run_oco_backtest(
            c_windows, ohlc, d=best_cfg["d"], spread=stage_b.SPREAD_CANON, slippage=stage_b.SLIPPAGE,
            horizon_bars=int(best_cfg["timeout_bars"]), placement=best_cfg["placement"],
            exit_mode="fixed_SL_TP", sl_atr=best_cfg["sl_atr"], tp_atr=best_cfg["tp_atr"],
            one_position=True)
        downstream_pf = stage_b.profit_factor([t.pnl_net for t in trades])
        try:
            frozen_pf = json.loads((OUT_DIR / "stage_b.json").read_text(encoding="utf-8"))["best"]["pf_net"]
        except (KeyError, TypeError):
            frozen_pf = None

    c1 = delta >= 0.02
    c2 = n_val_eval >= 100
    candidate = bool(c1 and c2 and downstream_pf is not None and downstream_pf >= 1.3
                     and (frozen_pf is None or downstream_pf >= frozen_pf))
    result = {
        "status": "OK",
        "target_rate_train": res["target_rate"],
        "target_rate_in_gate": bool(0.03 <= res["target_rate"] <= 0.15),
        "auc_meta_oos_val_select": auc_meta_oos,
        "auc_hour_atr_oos_val_select": auc_base_oos,
        "delta_auc_vs_hour_atr": float(delta),
        "cutoff": float(cutoff),
        "n_fit": res["n_fit"],
        "n_val_eval_selected": n_val_eval,
        "downstream_pf": downstream_pf,
        "frozen_pf": frozen_pf,
        "gate_c1_delta_auc": bool(c1),
        "gate_c2_n_val_eval": bool(c2),
        "verdict": "CANDIDATE" if candidate else "DIAGNOSTIC_ONLY",
        "allowed_max_verdict": ALLOWED_MAX_VERDICT,
    }
    Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result


# --------------------------------------------------------------------------------------
# Stage D
# --------------------------------------------------------------------------------------
def run_stage_d(output_json: Path, source_splits: dict | None = None) -> dict:
    import stage_b, stage_d
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import roc_auc_score

    sb = json.loads((OUT_DIR / "stage_b.json").read_text(encoding="utf-8"))
    cfg = sb.get("best_config")
    result: dict = {"status": "OK", "allowed_max_verdict": ALLOWED_MAX_VERDICT}
    if not cfg:
        result.update({"verdict": "DIAGNOSTIC_ONLY", "reason": "no best_config"})
        Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
        return result

    ohlc = _load_ohlc()
    fams = _val_eval_families(ohlc)
    windows = fams.get(cfg["family"])
    common = dict(d=cfg["d"], spread=stage_b.SPREAD_CANON, slippage=stage_b.SLIPPAGE,
                  horizon_bars=int(cfg["timeout_bars"]), placement=cfg["placement"],
                  sl_atr=cfg["sl_atr"], tp_atr=cfg["tp_atr"], one_position=True)
    timeout_trades = stage_b.run_oco_backtest(windows, ohlc, exit_mode="fixed_H", **common)
    d1_trades = stage_b.run_oco_backtest(windows, ohlc, exit_mode="two_regime", **common)
    timeout_pf = stage_b.profit_factor([t.pnl_net for t in timeout_trades])
    d1_pf = stage_b.profit_factor([t.pnl_net for t in d1_trades])

    def _cluster_p05(trades):
        if not trades:
            return 0.0
        df = pd.DataFrame({"trade_id": range(len(trades)), "pnl": [t.pnl_net for t in trades]})
        return stage_d.cluster_bootstrap_pf_p05(df, n_resamples=2000, seed=0)

    d1_bs = _cluster_p05(d1_trades)
    d1_candidate = (d1_pf > timeout_pf and d1_pf >= 1.3 and d1_bs > 1.0)

    # D2 — диагностика иссякания: fit на train+val_select барах (fixed_H best canon), eval на val_eval
    past_windows = []
    import frozen_loader
    sel = frozen_loader.load_selected_windows()
    past = sel[sel["split"].isin(["train", "val_select"])]
    past = _join_ohlc(past[["time"]], ohlc)
    past_trades = stage_b.run_oco_backtest(past, ohlc, exit_mode="fixed_H", **common)
    past_bars = stage_b.export_trade_bars(past_trades, ohlc)
    ve_bars = stage_b.export_trade_bars(timeout_trades, ohlc)
    d2 = {"status": "DIAGNOSTIC_ONLY"}
    if len(past_bars) and len(ve_bars):
        def _label(bars):
            bars = bars.sort_values(["trade_id", "bars_held"]).copy()
            bars["fav_now"] = bars["mfe_so_far_atr"]
            nxt = bars.groupby("trade_id")["mfe_so_far_atr"].shift(-2)
            bars["fav_plus2"] = nxt.fillna(bars["mfe_so_far_atr"])
            return stage_d.exhaustion_label(bars.rename(columns={"fav_now": "fav_now_atr"})
                                            .assign(fav_plus2_atr=bars["fav_plus2"]))
        y_past = _label(past_bars)
        mask_past = past_bars["bars_held"] <= 4
        Xp = past_bars[mask_past][stage_d.EXIT_BAR_FEATURES].fillna(0.0)
        yp = y_past[mask_past]
        if yp.nunique() > 1 and len(Xp) > 50:
            clf = LogisticRegression(max_iter=1000).fit(Xp, yp)
            y_ve = _label(ve_bars)
            mask_ve = ve_bars["bars_held"] <= 4
            Xv = ve_bars[mask_ve][stage_d.EXIT_BAR_FEATURES].fillna(0.0)
            yv = y_ve[mask_ve]
            if yv.nunique() > 1 and len(Xv) > 20:
                d2 = {"status": "DIAGNOSTIC_ONLY", "n_fit_bars": int(len(Xp)),
                      "exhaustion_rate_past": float(yp.mean()),
                      "auc_exhaustion_val_eval": float(roc_auc_score(yv, clf.predict_proba(Xv)[:, 1])),
                      "note": "in-cycle diagnostic; no exit rule derived from D2"}
    result.update({
        "timeout_only": {"pf_net": float(timeout_pf), "n_trades": len(timeout_trades)},
        "d1_two_regime": {"pf_net": float(d1_pf), "bs_p05_cluster": float(d1_bs),
                          "n_trades": len(d1_trades), "delta_pf_vs_timeout": float(d1_pf - timeout_pf)},
        "d2_exhaustion": d2,
        "verdict": "CANDIDATE" if d1_candidate else "DIAGNOSTIC_ONLY",
    })
    Path(output_json).write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    return result


def main(argv=None):
    p = argparse.ArgumentParser()
    p.add_argument("--stage", choices=["a", "b", "c", "d", "all"], default="all")
    args = p.parse_args(argv)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    src = None
    if args.stage in ("a", "b", "c", "d", "all"):
        src = _load_source_splits()
    if args.stage in ("a", "all"):
        run_stage_a(OUT_DIR / "stage_a.json", OUT_DIR / "stage_a_rows.csv", source_splits=src)
    if args.stage in ("b", "all"):
        run_stage_b_if_passed(OUT_DIR / "stage_a.json", OUT_DIR / "stage_b.json", source_splits=src)
    if args.stage in ("c", "all"):
        run_stage_c(OUT_DIR / "stage_c.json", source_splits=src)
    if args.stage in ("d", "all"):
        run_stage_d(OUT_DIR / "stage_d.json", source_splits=src)


if __name__ == "__main__":
    main()
