import importlib.util
from pathlib import Path
import pandas as pd


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_merge_subject_metrics():
    bm = _load("exercises/06_merging_datasets/broken_merge.py", "broken_merge")

    metrics = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-002", "sub-003"],
            "mean_connectivity": [0.1, 0.2, 0.15],
        }
    )
    demo = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-002", "sub-003", "sub-004"],
            "age": [10, 12, 14, 16],
        }
    )
    beh = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-003", "sub-004"],
            "working_memory": [80, 85, 90],
        }
    )
    merged = bm.merge_subject_metrics(metrics, demo, beh)
    assert set(merged["subject_id"]) == {"sub-001", "sub-002", "sub-003"}
    assert "age" in merged.columns and "working_memory" in merged.columns
