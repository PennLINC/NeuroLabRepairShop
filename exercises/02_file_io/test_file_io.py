import sys
import importlib.util
from pathlib import Path

import pandas as pd


def _generate(tmp_path: Path):
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "scripts"))
    from generate_synthetic_data import generate_dataset

    generate_dataset(tmp_path, n_subjects=5, n_trs=10, n_rois=6, seed=0)


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_load_demographics(tmp_path):
    _generate(tmp_path)
    bio = _load("exercises/02_file_io/broken_io.py", "broken_io")

    df = bio.load_demographics(tmp_path)
    assert isinstance(df, pd.DataFrame)
    assert set(
        ["subject_id", "age", "sex", "handedness", "FD_mean", "FD_max"]
    ).issubset(df.columns)
    assert len(df) == 5


def test_load_subject_timeseries(tmp_path):
    _generate(tmp_path)
    bio = _load("exercises/02_file_io/broken_io.py", "broken_io")

    ts = bio.load_subject_timeseries("sub-001", tmp_path)
    assert ts.shape[0] == 10
    assert ts.shape[1] == 6
