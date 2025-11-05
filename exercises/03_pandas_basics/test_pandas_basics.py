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


def test_standardize_columns_and_filter():
    ops = _load("exercises/03_pandas_basics/broken_pandas_ops.py", "broken_pandas_ops")

    raw = pd.DataFrame(
        {
            "SubjectID": ["sub-001", "sub-002", "sub-003", "sub-004"],
            "AGE": [10, 12.5, 18, 16.2],
            "Sex": ["F", "M", "M", "F"],
            "Hand": ["R", "R", "L", "R"],
        }
    )

    std = ops.standardize_columns(raw)
    assert "AGE" in raw.columns
    assert "age" in std.columns

    out = ops.filter_by_age(std, 12, 17)
    assert set(out["subject_id"]) == {"sub-002", "sub-004"}
