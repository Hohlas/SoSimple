import importlib.util, sys
from pathlib import Path
import json
import pandas as pd
import pytest

_MOD = Path(__file__).resolve().parents[1] / "statistics" / "oco_straddle" / "frozen_loader.py"
_spec = importlib.util.spec_from_file_location("frozen_loader", _MOD)
frozen_loader = importlib.util.module_from_spec(_spec)
sys.modules["frozen_loader"] = frozen_loader
_spec.loader.exec_module(frozen_loader)

def test_frozen_rule_hash_matches_canonical():
    a = frozen_loader.load_frozen_artifacts(Path("."))
    assert a["rule_hash"] == "56361f12104b55c4cac6bd04426349f71d8944c139563a8c9b68d3b25e97deaf"
    assert a["frozen_config_hash"] == "ee2701d0566e910e8a0fb10c6d4f5a8916d2b4e5b903e9dc50f39354344e86b6"
    assert a["contract_status"]["status"] == "PASS"
    assert a["locked_test"] == "not_opened"
    assert a["frozen_rule"]["profile"] == "simple_combined"
    assert a["frozen_rule"]["selected_fraction"] == 0.05

def test_tampered_frozen_config_hash_aborts(tmp_path):
    src = Path(__file__).resolve().parents[1] / "ML/reports/entry_based_movement_filter_freeze.json"
    dst = tmp_path / "ML/reports/entry_based_movement_filter_freeze.json"
    dst.parent.mkdir(parents=True)
    art = json.loads(src.read_text(encoding="utf-8"))
    art["frozen_config_hash"] = "0" * 64
    dst.write_text(json.dumps(art), encoding="utf-8")
    with pytest.raises(AssertionError):
        frozen_loader.load_frozen_artifacts(tmp_path)

def test_selected_windows_only_val_eval_is_oos():
    dfs = frozen_loader.load_selected_windows(split_filter="val_eval")
    # из freeze.json val_eval selected_n=333
    assert len(dfs) == 333
    assert set(dfs["split"].unique()) == {"val_eval"}
    assert dfs["selected"].all()
    assert dfs["time"].is_monotonic_increasing

def test_validate_splits_no_failures():
    arts = frozen_loader.load_frozen_artifacts(Path("."))
    fails = frozen_loader.validate_oco_splits(arts)
    assert fails == []  # все freeze-гейты уже PASS в отчёте 2026-07-08

def test_cutoffs_are_pre_registered():
    cuts = frozen_loader.get_frozen_cutoffs()
    # значения из entry_based_movement_filter_freeze_score_cutoffs.csv (в freeze.json ключ score_cutoffs = null)
    assert abs(cuts["val_select"] - 9.01539654586606) < 1e-9
    assert abs(cuts["val_eval"] - 14.313095375478142) < 1e-9
    assert abs(cuts["train"] - 7.77124142635351) < 1e-9

def test_random_baseline_lift_is_far_below_frozen():
    arts = frozen_loader.load_frozen_artifacts(Path("."))
    rb = arts["random_baseline"]
    assert rb["p95_movement_lift"] < 1.15
    assert arts["validation_metrics"]["val_eval"]["movement_lift"] > 2.0
