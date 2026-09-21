import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_b.py"
_spec = importlib.util.spec_from_file_location("stage_b", _MOD)
stage_b = importlib.util.module_from_spec(_spec)
sys.modules["stage_b"] = stage_b
_spec.loader.exec_module(stage_b)

def _times(n):
    return pd.date_range("2023-01-02", periods=n, freq="H")

def test_single_long_trigger_and_fixed_exit():
    # сигнал t=0 close=100 ATR=10 d=0.5 => upper=105 lower=95; бар t+1 high=106 low=100 => только upper => long
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105], "high":[101,106,104,105,106,107], "low":[99,100,100,101,102,103], "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "BUY"  # upper trigger => long
    assert trades[0].exit_reason == "timeout"

def test_whipsaw_pessimistic_loss():
    # бар t+1 high пробивает upper и low пробивает lower одновременно => pessimistic: худшая сторона, вторая нога отменяется
    ohlc = pd.DataFrame({"time":_times(5), "open":[100,101,102,103,104], "high":[101,110,103,104,105], "low":[99,90,100,101,102], "close":[100,100,102,103,104], "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    # при whipsaw gross должен быть ≤0 (пессимистичный выбор стороны)
    assert trades[0].pnl_gross <= 0

def test_whipsaw_takes_worst_side_even_if_other_profitable():
    # B4: одна сторона прибыльна (BUY: +15), другая убыточна (SELL: −25) →
    # пессимистичный контракт обязан выбрать SELL, а не сторону с меньшим пробоем.
    ohlc = pd.DataFrame({"time":_times(5), "open":[100,101,102,103,120], "high":[101,110,103,104,121], "low":[99,90,101,102,119], "close":[100,100,102,103,120], "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "SELL"
    assert trades[0].pnl_gross == -25.0

def test_ttl_entry_on_later_bar():
    # K7: TTL=H — касания на t+1 нет (high 101<105, low 99>95), первое касание на t+2 => 1 сделка.
    ohlc = pd.DataFrame({"time":_times(7), "open":[100,101,102,103,104,105,106], "high":[101,101,106,107,108,109,110], "low":[99,99,100,101,102,103,104], "close":[100,101,103,104,105,106,107], "ATR":[10]*7})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "BUY"
    assert trades[0].entry_time == pd.Timestamp("2023-01-02 02:00")

def test_first_touch_wins_across_bars():
    # K7: t+1 касается только lower (SELL-нога), t+2 — upper: побеждает первое касание, SELL.
    ohlc = pd.DataFrame({"time":_times(7), "open":[100,101,102,103,104,105,106], "high":[101,101,110,108,109,110,111], "low":[99,90,100,101,102,103,104], "close":[100,95,103,104,105,106,107], "ATR":[10]*7})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert len(trades) == 1
    assert trades[0].side == "SELL"

def test_gross_net_cost_separation():
    # B6: pnl_gross — до издержек, pnl_net = gross − (spread + slippage) = gross − 0.6
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105], "high":[101,106,104,105,106,107], "low":[99,100,100,101,102,103], "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    t = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3)[0]
    assert abs(t.pnl_net - (t.pnl_gross - 0.6)) < 1e-9

def test_no_trigger_no_trade():
    ohlc = pd.DataFrame({"time":_times(5), "open":[100]*5, "high":[101]*5, "low":[99]*5, "close":[100]*5, "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=1.0, spread=0.4, slippage=0.2, horizon_bars=3, fill_contract="pessimistic")
    assert trades == []

def test_profit_factor_and_bootstrap():
    assert stage_b.profit_factor([2,-1]) == 2.0
    assert stage_b.profit_factor([]) == 0.0
    pnls = [0.5]*100 + [-0.4]*80
    lo = stage_b.stationary_bootstrap_ci(pnls, expected_block=5, n_resamples=500, seed=7)
    assert 0 < lo < stage_b.profit_factor(pnls)

def test_yearly_pf_split():
    import datetime
    trades = [stage_b.OcoTrade(pd.Timestamp("2023-06-01"), pd.Timestamp("2023-06-01 03:00"), "BUY", 100, 101, 1, 0.8, "timeout", 0.5, "canon"),
              stage_b.OcoTrade(pd.Timestamp("2024-06-01"), pd.Timestamp("2024-06-01 03:00"), "SELL", 100, 99, -1, -1.2, "timeout", 0.5, "canon")]
    yp = stage_b.yearly_pf(trades)
    assert 2023 in yp and 2024 in yp

def test_select_canonical_params_two_to_three():
    # B8: из статистики Task 2 собирается 2-3 канона: d_star + челленджеры ±0.5,
    # SL/TP из статистики, timeout из хазарда. Без просмотра val_eval PnL.
    stats = {"param_stats_status": "OK", "d_star": 1.0,
             "exits": {"SL_atr": 1.2, "TP_atr": 2.1, "status": "OK"},
             "hazard": {"timeout_bars": 3}}
    cans = stage_b.select_canonical_params(stats)
    assert 2 <= len(cans) <= 3
    ds = sorted(c["d"] for c in cans)
    assert ds[0] >= 0.3 and ds[-1] <= 2.0
    assert all(c["sl_atr"] == 1.2 and c["tp_atr"] == 2.1 and c["timeout_bars"] == 3 for c in cans)
    assert all(0.3 <= c["d"] <= 2.0 for c in cans)

def test_select_canonical_params_refuses_without_stats():
    # K2: нет статистики — ValueError, а не фабрикованные константы.
    import pytest
    with pytest.raises(ValueError):
        stage_b.select_canonical_params({"param_stats_status": "ABORT_NO_TRIGGERS"})


def test_fixed_sl_tp_tp_hit():
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105],
                         "high":[101,106,110,116,108,107], "low":[99,100,100,101,102,103],
                         "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2,
                                      horizon_bars=3, exit_mode="fixed_SL_TP", sl_atr=1.0, tp_atr=1.0)
    assert len(trades) == 1
    assert trades[0].exit_reason == "tp"
    assert abs(trades[0].pnl_gross - 10.0) < 1e-9  # 115 - 105

def test_fixed_sl_tp_double_touch_is_sl_first():
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105],
                         "high":[101,106,116,108,108,107], "low":[99,100,94,101,102,103],
                         "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2,
                                      horizon_bars=3, exit_mode="fixed_SL_TP", sl_atr=1.0, tp_atr=1.0)
    assert trades[0].exit_reason == "sl"
    assert abs(trades[0].pnl_gross - (-10.0)) < 1e-9  # 95 - 105

def test_trailing_locks_profit():
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105],
                         "high":[101,106,130,125,120,119], "low":[99,100,120,119,118,117],
                         "close":[100,102,103,104,105,106], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2,
                                      horizon_bars=3, exit_mode="trailing", sl_atr=1.0, trail_atr=1.0)
    assert len(trades) == 1
    assert trades[0].exit_reason == "trailing"
    assert abs(trades[0].exit_price - 120.0) < 1e-9  # ext 130 - trail 10
    assert abs(trades[0].pnl_gross - 15.0) < 1e-9

def test_one_position_skips_overlap():
    ohlc = pd.DataFrame({"time":_times(10), "open":[100,101,102,103,104,105,106,107,108,109],
                         "high":[101,106,104,105,106,107,108,109,110,111],
                         "low":[99,100,100,101,102,103,104,105,106,107],
                         "close":[100,102,103,104,105,106,107,108,109,110], "ATR":[10]*10})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00", "2023-01-02 01:00"]),
                            "ATR":[10,10], "close":[100,101]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2,
                                      horizon_bars=3, one_position=True)
    assert len(trades) == 1
    assert stage_b.run_oco_backtest.last_skipped["overlap"] == 1

def test_ambiguous_same_bar_rate_reported():
    ohlc = pd.DataFrame({"time":_times(5), "open":[100,101,102,103,104],
                         "high":[101,110,103,104,105], "low":[99,90,100,101,102],
                         "close":[100,100,102,103,104], "ATR":[10]*5})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3)
    assert stage_b.run_oco_backtest.last_diagnostics["ambiguous_same_bar_rate"] == 1.0

def test_corridor_placement_uses_corridor_levels():
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105],
                         "high":[110,116,108,109,110,111], "low":[100,100,100,101,102,103],
                         "close":[105,110,108,109,110,111], "ATR":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[105]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2,
                                      horizon_bars=3, placement="corridor", corridor_n=1)
    assert len(trades) == 1
    assert abs(trades[0].trigger_price - 115.0) < 1e-9  # corridor_high(110) + 0.5*10

def test_export_trade_bars_columns():
    ohlc = pd.DataFrame({"time":_times(6), "open":[100,101,102,103,104,105],
                         "high":[101,106,104,105,106,107], "low":[99,100,100,101,102,103],
                         "close":[100,102,103,104,105,106], "ATR":[10]*6, "atr14":[10]*6})
    windows = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00"]), "ATR":[10], "close":[100]})
    trades = stage_b.run_oco_backtest(windows, ohlc, d=0.5, spread=0.4, slippage=0.2, horizon_bars=3)
    bars = stage_b.export_trade_bars(trades, ohlc)
    assert {"trade_id","bars_held","close","mae_so_far_atr","mfe_so_far_atr","momentum_2b_atr"}.issubset(bars.columns)
    assert bars["trade_id"].nunique() == 1
    assert bars["bars_held"].max() >= 1

def test_effective_profit_years_concentration():
    # 2 года, прибыль поровну => 2.0; вся в одном => 1.0
    even = [{"gross_profit": 10.0}, {"gross_profit": 10.0}]
    one = [{"gross_profit": 10.0}, {"gross_profit": 0.0}]
    assert abs(stage_b.effective_profit_years(even) - 2.0) < 1e-9
    assert abs(stage_b.effective_profit_years(one) - 1.0) < 1e-9
    assert stage_b.effective_profit_years([{"gross_profit": 0.0}]) == 0.0
