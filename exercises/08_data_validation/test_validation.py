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


def test_validate_demographics_happy_path():
    bv = _load("exercises/08_data_validation/broken_validation.py", "broken_validation")

    df = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-002"],
            "age": [12.5, 16.2],
            "sex": ["F", "M"],
            "handedness": ["R", "L"],
            "FD_mean": [0.12, 0.20],
            "FD_max": [0.5, 0.7],
        }
    )
    bv.validate_demographics(df)


def test_validate_demographics_bad_age():
    bv = _load("exercises/08_data_validation/broken_validation.py", "broken_validation")

    df = pd.DataFrame(
        {
            "subject_id": ["sub-001"],
            "age": [20],
            "sex": ["F"],
            "handedness": ["R"],
            "FD_mean": [0.1],
            "FD_max": [0.2],
        }
    )
    with pytest.raises(AssertionError):
        bv.validate_demographics(df)
