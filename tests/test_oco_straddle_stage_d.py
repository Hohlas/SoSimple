import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_d.py"
_spec = importlib.util.spec_from_file_location("stage_d", _MOD)
stage_d = importlib.util.module_from_spec(_spec)
sys.modules["stage_d"] = stage_d
_spec.loader.exec_module(stage_d)

def test_two_regime_trailing_schedule():
    assert abs(stage_d.two_regime_trailing(1, 1.2) - 1.8) < 1e-9   # 1.5·SL0 рано
    assert abs(stage_d.two_regime_trailing(2, 1.2) - 1.8) < 1e-9
    assert abs(stage_d.two_regime_trailing(3, 1.2) - 1.2) < 1e-9   # 1.0·SL0 поздно
    assert abs(stage_d.two_regime_trailing(6, 1.2) - 1.2) < 1e-9

def test_exhaustion_label_epsilon():
    # приращение fav за 2 бара <0.1 ATR → иссякло (1); иначе 0
    df = pd.DataFrame({"fav_now_atr": [1.0, 1.0], "fav_plus2_atr": [1.05, 1.5]})
    lab = stage_d.exhaustion_label(df)
    assert lab.tolist() == [1, 0]

def test_no_floating_pnl_in_features():
    assert "floating" not in " ".join(stage_d.EXIT_BAR_FEATURES)
    assert "unrealized" not in " ".join(stage_d.EXIT_BAR_FEATURES)
    assert "pnl" not in " ".join(stage_d.EXIT_BAR_FEATURES)

def test_cluster_bootstrap_groups_by_trade():
    # CI по сделкам, не по барам: при дублировании баров внутри сделок интервал не сужается
    rng = np.random.default_rng(3)
    import pandas as pd
    df = pd.DataFrame({"trade_id": [1]*50 + [2]*50, "pnl": list(rng.normal(0.1, 1, 50)) + list(rng.normal(-0.1, 1, 50))})
    lo1 = stage_d.cluster_bootstrap_pf_p05(df, n_resamples=200, seed=0)
    df2 = pd.DataFrame({"trade_id": [1]*500 + [2]*500,
                        "pnl": list(rng.normal(0.1, 1, 500)) + list(rng.normal(-0.1, 1, 500))})
    lo2 = stage_d.cluster_bootstrap_pf_p05(df2, n_resamples=200, seed=0)
    assert abs(lo1 - lo2) < 0.5  # число баров не раздувает уверенность
