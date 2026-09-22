"""Загрузчик замороженного movement-фильтра и его артефактов для OCO-стрэддла (idea-02).

Контракт заморожен в ML/reports/entry_based_movement_filter_freeze.json:
profile=simple_combined, model=extra_trees_small, horizon=H3, target=entry_movement,
top_fraction=0.05, seeds 42-44. Загрузчик побайтно сверяет rule_hash, frozen_config_hash,
статус контракта, locked_test и sha256 исходных артефактов; при любом расхождении бросает
AssertionError (ABORT_CONTRACT_FAIL).
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import pandas as pd

REPO_ROOT = Path(__file__).resolve().parents[2]
FREEZE_JSON = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze.json"
SCORES_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_scores.csv"
SELECTED_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_selected_rows.csv"
CUTOFFS_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_score_cutoffs.csv"
YEARLY_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_yearly.csv"
RANDOM_CSV = REPO_ROOT / "ML/reports/entry_based_movement_filter_freeze_random_baseline.csv"

FROZEN_RULE_EXPECTED = {
    "profile": "simple_combined",
    "model_key": "extra_trees_small",
    "horizon": 3,
    "target_family": "entry_movement",
    "threshold_type": "top_fraction",
    "selected_fraction": 0.05,
    "score_aggregation": "median_across_rerun_seeds",
    "seeds": [42, 43, 44],
}


def _sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def _resolve(base_dir: Path, p: Path) -> Path:
    """CSV/JSON-константы заданы от REPO_ROOT; при явном base_dir пересчитываем их относительно него."""
    return base_dir / p.relative_to(REPO_ROOT)


def load_frozen_artifacts(base_dir: Path = REPO_ROOT) -> dict:
    art = json.loads(_resolve(base_dir, FREEZE_JSON).read_text(encoding="utf-8"))
    # строгая сверка контракта — как в benchmark_entry_based_movement_filter_freeze.py
    assert art["contract_status"]["status"] == "PASS", art["contract_status"]
    assert art["locked_test"] == "not_opened"
    assert art["frozen_rule"] == FROZEN_RULE_EXPECTED
    assert art["rule_hash"] == "56361f12104b55c4cac6bd04426349f71d8944c139563a8c9b68d3b25e97deaf"
    assert art["frozen_config_hash"] == "ee2701d0566e910e8a0fb10c6d4f5a8916d2b4e5b903e9dc50f39354344e86b6"
    # байтовая сверка исходных артефактов фильтра (source_*_hash в freeze.json)
    for path_key, hash_key in (("source_movement_filter_path", "source_movement_filter_hash"),
                               ("source_amplitude_path", "source_amplitude_hash")):
        src = _resolve(base_dir, REPO_ROOT / art[path_key])
        assert _sha256_file(src) == art[hash_key], f"{path_key} sha256 mismatch"
    # дополнительно отдать parsed CSV для удобства
    art["_scores_df"] = pd.read_csv(_resolve(base_dir, SCORES_CSV))
    art["_selected_df"] = pd.read_csv(_resolve(base_dir, SELECTED_CSV))
    art["_cutoffs_df"] = pd.read_csv(_resolve(base_dir, CUTOFFS_CSV))
    return art


def load_selected_windows(split_filter: str | None = None) -> pd.DataFrame:
    """Окна `selected=true` (окна OCO-теста), отсортированы по `time`.

    ATR/close в источнике отсутствуют (аудит В3) — вызывающий код джойнит их из того
    же OHLC по `time`: ATR исполнения = `atr14`, close = `close`.
    """
    df = pd.read_csv(SCORES_CSV, parse_dates=["time"])
    sel = df[df["selected"] == True].copy()
    if split_filter is not None:
        sel = sel[sel["split"] == split_filter]
    sel = sel.sort_values("time").reset_index(drop=True)
    return sel


def get_frozen_cutoffs() -> dict[str, float]:
    df = pd.read_csv(CUTOFFS_CSV)
    # scope==split
    sub = df[df["scope"] == "split"]
    return {row["split"]: float(row["score_cutoff"]) for _, row in sub.iterrows()}


def validate_oco_splits(artifacts: dict) -> list[str]:
    """Проверка freeze-гейтов, что уже пройдены замороженным фильтром."""
    from ML.baseline.benchmark_entry_based_movement_filter_freeze import freeze_gate_failures
    metrics = {**artifacts.get("validation_metrics", {}), **artifacts.get("disclosure_metrics", {}),
               "score_cutoff_diagnostics": artifacts.get("score_cutoff_diagnostics", {}),
               "random_baseline": artifacts.get("random_baseline", {})}
    return freeze_gate_failures(metrics)
