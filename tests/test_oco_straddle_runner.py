import importlib.util, sys, json
from pathlib import Path

_MOD = Path(__file__).resolve().parents[1] / "statistics/oco_straddle/run_oco_straddle.py"
_spec = importlib.util.spec_from_file_location("run_oco", _MOD)
mod = importlib.util.module_from_spec(_spec)
sys.modules["run_oco"] = mod
_spec.loader.exec_module(mod)

def test_runner_writes_stage_a_json(tmp_path):
    out = tmp_path / "stage_a.json"
    mod.run_stage_a(output_json=out, output_rows=tmp_path/"rows.csv")
    assert out.exists()
    data = json.loads(out.read_text())
    assert "stage_a_kill" in data
    assert "d_grid" in data
    assert "horizons" in data

def test_runner_stage_b_requires_stage_a_pass(tmp_path):
    # если Stage A NO_ROOM — Stage B должен вернуть skipped
    res = mod.run_stage_b_if_passed(stage_a_json=tmp_path/"missing.json", output_json=tmp_path/"stage_b.json")
    assert res["status"] == "SKIPPED_STAGE_A_KILL" or res["status"] == "MISSING_STAGE_A"
