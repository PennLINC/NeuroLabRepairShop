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


def test_motion_censor_and_impute():
    bc = _load("exercises/04_data_cleaning/broken_cleaning.py", "broken_cleaning")

    rng = np.random.default_rng(0)
    df = pd.DataFrame({"A": rng.normal(size=10), "B": rng.normal(size=10)})
    fd = pd.Series([0.1, 0.2, 0.6, 0.05, 0.8, 0.3, 0.2, 0.51, 0.4, 0.1])
    censored = bc.motion_censor(df, fd, fd_threshold=0.5)
    assert len(censored) == 7

    df2 = df.copy()
    df2.loc[2, "A"] = np.nan
    out = bc.impute_missing_with_mean(df2)
    assert out.isna().sum().sum() == 0


def test_remove_outliers():
    bc = _load("exercises/04_data_cleaning/broken_cleaning.py", "broken_cleaning")

    df = pd.DataFrame({"x": [0, 0, 0, 10], "y": [1, 1, 1, -10]})
    cleaned = bc.remove_outliers(df, z_thresh=3.0)
    assert len(cleaned) == 3
