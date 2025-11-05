import pandas as pd
import pytest


def test_validate_demographics_happy_path():
    from exercises.08_data_validation import broken_validation as bv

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
    # Should not raise when implemented
    bv.validate_demographics(df)


def test_validate_demographics_bad_age():
    from exercises.08_data_validation import broken_validation as bv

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


