import importlib.util, sys
from pathlib import Path
import pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/check_data.py"
_spec = importlib.util.spec_from_file_location("check_data", _MOD)
mod = importlib.util.module_from_spec(_spec)
sys.modules["check_data"] = mod
_spec.loader.exec_module(mod)

def test_time_alignment_basic(tmp_path):
    # синтетика: 3 окна, одно без OHLC-бара
    scores = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00","2023-01-02 01:00","2023-01-02 02:00"]), "selected":[True,True,True]})
    ohlc = pd.DataFrame({"time": pd.to_datetime(["2023-01-02 00:00","2023-01-02 01:00"]), "open":[1,1], "high":[2,2], "low":[0.9,0.9], "close":[1.5,1.5], "ATR":[0.5,0.5]})
    res = mod.validate_entry_time_contract(scores, ohlc)
    assert "missing_ohlc_bar" in res["warnings"]

def test_atr_missing_flags(tmp_path):
    df = pd.DataFrame({"ATR":[0.5, None, 0.0]})
    assert mod.atr_missing_rate(df) > 0.3

def test_ohlc_time_join_real_smoke():
    # K3: на реальных файлах time в scores = datetime64, в OHLC = object.
    # Тест ловит dtype-mismatch join, который синтетика (обе стороны datetime) не видит.
    # Аудит К5 (измерено 2026-09-21): 141 бар scores отсутствует в H1-экспорте, но ВСЕ
    # selected-окна покрыты (missing среди selected == 0) — гейтим только selected.
    import pytest
    p = Path("MT/MQL4/Files/XAUUSD_H1_OHLC.csv")
    if not p.exists():
        pytest.skip("no ohlc")
    scores = pd.read_csv("ML/reports/entry_based_movement_filter_freeze_scores.csv", parse_dates=["time"])
    ohlc = pd.read_csv(p, sep=";", parse_dates=["time"])
    res = mod.validate_entry_time_contract(scores[scores["selected"] == True], ohlc)
    assert res["missing_n"] == 0
    res_all = mod.validate_entry_time_contract(scores, ohlc)
    assert res_all["missing_n"] > 0  # несSelected-бары вне среза OHLC — раскрываются в warnings
    assert "missing_ohlc_bar" in res_all["warnings"]

def test_check_oco_data_smoke():
    # smoke на реальных артефактах — требует наличия файлов, иначе skip
    import pytest
    if not Path("ML/reports/entry_based_movement_filter_freeze_scores.csv").exists():
        pytest.skip("no freeze scores")
    res = mod.check_oco_data()
    assert "val_eval" in res["coverage"]
    assert res["coverage"]["val_eval"]["selected_n"] == 333  # аудит К3: ключ coverage

def test_trigger_mfe_mae_from_trigger_not_close():
    # B7: MFE/MAE меряются от цены ТРИГГЕРА по сработавшей ноге, а не от close[t].
    # entry=100 ATR=10 d=0.5 => upper=105; бар t+1 high=110 low=104, выход t+3 open=108.
    # BUY-нога, окно удержания t+1..t+3 (horizon=3, entry-anchored; exec=t+1):
    # MFE=(110-105)/10=0.5 ATR, MAE=(105-min(104,103,102))/10=0.3 ATR (а не от 100!).
    # Семантика зафиксирована (аудит К4): MAE/MFE на ПОЛНОМ окне удержания — логично для SL.
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=6, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[100,101,102,103,104,108],
                         "high":[101,110,109,108,107,109], "low":[99,104,103,102,101,107],
                         "close":[100,106,105,104,103,108], "ATR":[10]*6})
    wins = pd.DataFrame({"time":[times[0]], "close":[100.0], "ATR":[10.0]})
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert len(df) == 1 and df.loc[0,"side"] == "BUY"
    assert abs(df.loc[0,"mfe_atr"] - 0.5) < 1e-9
    assert abs(df.loc[0,"mae_atr"] - 0.3) < 1e-9

def test_trigger_mfe_mae_ttl_first_touch():
    # K7: касания на t+1 нет, первое касание upper на t+2 → exec_idx=2, окно удержания 2..5.
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=7, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[100,101,102,103,104,105,106],
                         "high":[101,101,106,107,108,109,110], "low":[99,99,100,101,102,103,104],
                         "close":[100,101,103,104,105,106,107], "ATR":[10]*7,
                         "atr14":[10]*7})
    wins = pd.DataFrame({"time":[times[0]]})  # без ATR/close: явный join даёт atr14/close (аудит К2)
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert len(df) == 1 and df.loc[0,"side"] == "BUY" and int(df.loc[0,"exec_idx"]) == 2
    assert abs(df.loc[0,"mfe_atr"] - 0.3) < 1e-9  # max high 2..4 =108, (108-105)/10
    assert abs(df.loc[0,"mae_atr"] - 0.5) < 1e-9  # min low 2..4 =100, (105-100)/10

def test_trigger_mfe_mae_empty_is_not_silent():
    # K2: все окна без ATR и без atr14 → пустой df + счётчики (вызывающий код даёт ABORT).
    import pandas as pd
    times = pd.date_range("2023-01-02", periods=4, freq="h")
    ohlc = pd.DataFrame({"time": times, "open":[1]*4, "high":[2]*4, "low":[0.9]*4, "close":[1.5]*4})
    wins = pd.DataFrame({"time":[times[0]]})
    df = mod.compute_trigger_mfe_mae(wins, ohlc, d_grid=(0.5,), horizon_bars=3)
    assert df.empty and df.attrs["skipped"]["missing_atr"] == 1

def test_isotonic_curve_monotone_and_selects_d():
    # isotonic-кривая монотонна; d = минимальный k с нижней границей Wilson-CI >0 и долей ≥10%
    import pandas as pd, numpy as np
    rng = np.random.default_rng(0)
    # синтетика: чем больше пробой, тем выше шанс MFE_net>0
    brk = np.concatenate([rng.uniform(0.3,0.8,200), rng.uniform(1.2,2.0,200)])
    win = (rng.random(400) < (brk - 0.3) / 2.0).astype(int)
    df = pd.DataFrame({"breakout_atr": brk, "mfe_net_win": win})
    curve, d_star = mod.isotonic_breakout_curve(df)
    assert (curve["p_win"].diff().dropna() >= -1e-9).all()  # монотонность
    assert 0.3 <= d_star <= 2.0

def test_hazard_curve_selects_timeout():
    # hazard падает с удержанием; timeout = первый бар где hazard <10%
    import pandas as pd
    df = pd.DataFrame({"bars_held":[1]*100+[2]*100+[3]*100+[6]*100,
                       "continued":[1]*80+[0]*20 + [1]*40+[0]*60 + [1]*5+[0]*95 + [1]*2+[0]*98})
    hz = mod.hazard_continuation_curve(df)
    assert hz["timeout_bars"] == 3
    assert hz["hazard"][0] > hz["hazard"][-1]
