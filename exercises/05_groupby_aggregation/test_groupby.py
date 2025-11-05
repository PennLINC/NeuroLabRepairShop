import importlib.util
from pathlib import Path
import numpy as np
import pandas as pd


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_age_bin_aggregate_order_and_counts():
    bg = _load("exercises/05_groupby_aggregation/broken_groupby.py", "broken_groupby")

    demo = pd.DataFrame(
        {
            "subject_id": [f"sub-{i:03d}" for i in range(1, 11)],
            "age": [8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
            "FD_mean": np.linspace(0.1, 0.3, 10),
        }
    )
    bins = [8, 12, 15, 18]
    out = bg.age_bin_aggregate(demo, bins)
    assert len(out) == 3
    assert list(out["age_bin"]) == ["(8.0, 12.0]", "(12.0, 15.0]", "(15.0, 18.0]"]
