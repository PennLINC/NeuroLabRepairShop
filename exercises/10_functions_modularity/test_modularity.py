import importlib.util
from pathlib import Path
import pandas as pd
import pytest


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_analyze_roi_schema_and_validation():
    bm = _load(
        "exercises/10_functions_modularity/broken_modularity.py", "broken_modularity"
    )

    df = pd.DataFrame({"A": [1, 2, 3, 4], "B": [2, 2, 2, 2]})
    out = bm.analyze_roi(df, "A")
    assert set(out.keys()) == {"roi", "mean", "std"}
    assert out["roi"] == "A"

    with pytest.raises(KeyError):
        bm.analyze_roi(df, "C")
