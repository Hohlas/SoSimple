import importlib.util, sys
from pathlib import Path
import numpy as np, pandas as pd

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/stage_c.py"
_spec = importlib.util.spec_from_file_location("stage_c", _MOD)
stage_c = importlib.util.module_from_spec(_spec)
sys.modules["stage_c"] = stage_c
_spec.loader.exec_module(stage_c)

def test_feature_contract_no_future_no_pnl():
    assert "unrealized_pnl" not in stage_c.ENTRY_FEATURES
    assert "pnl" not in " ".join(stage_c.ENTRY_FEATURES)
    assert set(stage_c.ENTRY_FEATURES) == {"score","atr_ratio","cnt0","pwrsum0",
                                           "sin_hour","cos_hour","weekday"}

def test_fit_beats_hour_atr_on_synthetic():
    # синтетика: score информативен сверх часа → ΔAUC > 0
    rng = np.random.default_rng(1)
    n = 2000
    hour = rng.integers(0, 24, n)
    score = rng.normal(size=n)
    logit = score * 1.5 + (hour == 8) * 0.3
    y = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)
    df = pd.DataFrame({"score": score, "atr_ratio": rng.normal(1, 0.2, n),
                       "cnt0": rng.integers(1, 10, n), "pwrsum0": rng.uniform(0, 5, n),
                       "sin_hour": np.sin(2*np.pi*hour/24), "cos_hour": np.cos(2*np.pi*hour/24),
                       "weekday": rng.integers(0, 7, n), "target": y, "hour": hour})
    res = stage_c.fit_entry_calibrator(df)
    assert res["delta_auc_vs_hour_atr"] > 0.02

def test_threshold_gives_five_percent_duty_cycle():
    import numpy as np, pandas as pd
    rng = np.random.default_rng(2)
    df = pd.DataFrame({"p": rng.uniform(0, 1, 2000)})
    cut = stage_c.frozen_cutoff(df["p"], duty=0.05)
    sel = (df["p"] >= cut).mean()
    assert abs(sel - 0.05) < 0.01

def test_no_time_leakage_fit_before_eval():
    import pandas as pd
    fit = pd.DataFrame({"time": pd.to_datetime(["2021-01-01","2022-06-01"])})
    ev = pd.DataFrame({"time": pd.to_datetime(["2023-06-01"])})
    assert stage_c.validate_time_order(fit, ev) == []

def test_split_fit_eval_separates_frozen_splits():
    # B2: fit=train, gate=val_select — val_select никогда не входит в fit-множество.
    import pandas as pd
    df = pd.DataFrame({"split": ["train","train","val_select","val_eval"],
                       "time": pd.to_datetime(["2020-01-01","2020-06-01","2022-01-01","2024-01-01"])})
    fit, ev = stage_c.split_fit_eval(df)
    assert set(fit["split"]) == {"train"} and set(ev["split"]) == {"val_select"}
    assert stage_c.validate_time_order(fit, ev) == []
