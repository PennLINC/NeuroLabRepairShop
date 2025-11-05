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


def test_correlation_and_fisher_z():
    bt = _load("exercises/07_timeseries/broken_timeseries.py", "broken_timeseries")

    rng = np.random.default_rng(0)
    df = pd.DataFrame(rng.normal(size=(20, 5)), columns=[f"R{i}" for i in range(5)])
    corr = bt.roi_correlation_matrix(df)
    assert corr.shape == (5, 5)
    z = bt.fisher_z_transform(corr)
    assert z.shape == (5, 5)
