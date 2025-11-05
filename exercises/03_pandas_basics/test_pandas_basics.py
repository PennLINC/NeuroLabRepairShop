import pandas as pd


def test_standardize_columns_and_filter():
    from exercises.03_pandas_basics import broken_pandas_ops as ops

    raw = pd.DataFrame(
        {
            "SubjectID": ["sub-001", "sub-002", "sub-003", "sub-004"],
            "AGE": [10, 12.5, 18, 16.2],
            "Sex": ["F", "M", "M", "F"],
            "Hand": ["R", "R", "L", "R"],
        }
    )

    std = ops.standardize_columns(raw)
    # Original must not be mutated
    assert "AGE" in raw.columns
    assert "age" in std.columns

    # Filter to [12, 17]
    out = ops.filter_by_age(std, 12, 17)
    assert set(out["subject_id"]) == {"sub-002", "sub-004"}


