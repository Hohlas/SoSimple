import importlib.util, sys
from pathlib import Path
import pandas as pd, numpy as np

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_a.py"
_spec = importlib.util.spec_from_file_location("stage_a", _MOD)
stage_a = importlib.util.module_from_spec(_spec)
sys.modules["stage_a"] = stage_a
_spec.loader.exec_module(stage_a)

def test_idealized_payoff_long_side():
    # entry=100, ATR=10, d=0.5 => upper=105, low excursion игнорируется
    row = {"entry":100, "ATR":10}
    window = pd.DataFrame({"high":[108,109,107], "low":[99,98,97]})
    out = stage_a.idealized_payoff_for_row(row, window, d=0.5, spread=0.4, slippage=0.2)
    # max_high=109, payoff_long = 109-105=4, payoff_short = (95-97) <0, max=4, net=4-0.6=3.4
    assert abs(out["payoff_gross"] - 4.0) < 1e-9
    assert abs(out["payoff_net"] - 3.4) < 1e-9

def test_idealized_payoff_no_trigger():
    row = {"entry":100, "ATR":10}
    window = pd.DataFrame({"high":[102,103], "low":[99,98]})
    out = stage_a.idealized_payoff_for_row(row, window, d=0.5, spread=0.4, slippage=0.2)
    # highs 103 <105, lows 98 >95 => no trigger => payoff 0 - costs = -0.6 but floored at max(0, excursion)-costs
    assert out["payoff_net"] < 0  # убивает геометрию

def test_already_moved_share_computation():
    # already_up=3, already_dn=1, actual_up=10 => share_up=0.3, share_dn=0.1 => max=0.3 <0.5
    df = pd.DataFrame({"already_up":[3], "already_dn":[1], "actual_up":[10], "actual_dn":[10]})
    out = stage_a.attach_already_moved_share(df)
    assert abs(out.loc[0,"already_up_share"]-0.3) < 1e-9
    assert out.loc[0,"share_already_abs_over_50pct"] == False

def test_stage_a_kill_rule():
    metrics = {"median_already_share":0.57, "median_payoff_net_d0_5": -0.1, "median_payoff_net_d1_0": -0.2, "median_payoff_net_d1_5": -0.3}
    killed, reasons = stage_a.stage_a_kill(metrics, already_threshold=0.5)
    assert killed and any("already" in r for r in reasons)

def test_summarize_stage_a_median():
    df = pd.DataFrame({"already_up_share":[0.2,0.6,0.8], "already_dn_share":[0.1,0.5,0.9], "payoff_net_d0_5":[-1,0,2]})
    s = stage_a.summarize_stage_a(df)
    assert s["n_windows"] == 3
    assert "median_already_share" in s
    assert "median_payoff_net_d0_5" in s


def test_idealized_payoff_placement_corridor():
    # corridor_high=104, corridor_low=96, d=0.5, ATR=10 => upper=109, lower=91
    row = {"entry":100, "ATR":10, "corridor_high":104, "corridor_low":96}
    window = pd.DataFrame({"high":[110,111], "low":[89,90]})
    out = stage_a.idealized_payoff_placement(row, window, d=0.5, placement="corridor")
    # long: 111-109=2 ; short: 91-89=2 => gross 2
    assert abs(out["payoff_gross"] - 2.0) < 1e-9
    assert out["placement"] == "corridor"

def test_compute_daily_top5_windows_picks_ceiling_and_skips_small_days():
    times = pd.date_range("2023-01-02", periods=24, freq="h")
    df = pd.DataFrame({"time": times, "score": np.arange(24.0), "selected": False})
    # все 24 строки — одни сутки (2023-01-02), n>=10 => ceil(0.05*24)=2
    out = stage_a.compute_daily_top5_windows(df, min_n=10, frac=0.05)
    assert len(out) == 2
    assert set(out["score"]) == {22.0, 23.0}
    # 5 строк в сутках < min_n=10 => пусто
    small = df.head(5)
    assert stage_a.compute_daily_top5_windows(small, min_n=10).empty

def test_compute_quiet_windows_filters_by_ratio():
    times = pd.date_range("2023-01-02", periods=4, freq="h")
    scores = pd.DataFrame({"time": times, "score": [1, 2, 3, 4]})
    ratio = pd.Series([1.0, 1.3, 1.4, 1.1], index=times)
    out = stage_a.compute_quiet_windows(scores, ratio, x=1.25)
    assert list(out["score"]) == [2, 3]

def test_compute_already_moved_uses_row_fractal_price():
    times = pd.date_range("2023-01-02", periods=8, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[100]*8, "high":[100,105,110,109,108,107,106,105],
                         "low":[100,99,98,97,96,95,94,93], "close":[100,103,108,108,108,108,108,108]})
    rows = pd.DataFrame({"time":[times[0]], "fractal0_price":[95.0]})
    out = stage_a.compute_already_moved(rows, ohlc, fractal_prices=None, horizons=(3,))
    assert len(out) == 1
    # decision close=100, ref=95 => already_up=5; window t+1..t+3 high max=110 => actual_up=15
    assert abs(out.loc[0, "already_up"] - 5.0) < 1e-9
    assert abs(out.loc[0, "actual_up"] - 15.0) < 1e-9
    assert abs(out.loc[0, "already_up_share"] - 5.0/15.0) < 1e-9
