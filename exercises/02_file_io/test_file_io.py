import sys
from pathlib import Path

import pandas as pd


def _generate(tmp_path: Path):
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / "scripts"))
    from generate_synthetic_data import generate_dataset

    generate_dataset(tmp_path, n_subjects=5, n_trs=10, n_rois=6, seed=0)


def test_load_demographics(tmp_path):
    _generate(tmp_path)
    from exercises.02_file_io import broken_io as bio

    df = bio.load_demographics(tmp_path)
    assert isinstance(df, pd.DataFrame)
    assert set(["subject_id", "age", "sex", "handedness", "FD_mean", "FD_max"]).issubset(df.columns)
    assert len(df) == 5


def test_load_subject_timeseries(tmp_path):
    _generate(tmp_path)
    from exercises.02_file_io import broken_io as bio

    ts = bio.load_subject_timeseries("sub-001", tmp_path)
    assert ts.shape[0] == 10
    assert ts.shape[1] == 6


