"""
Exercise 03 (🔧 Beginner)

Pandas basics: column names, indexing, boolean masks (age filters).

# LEARNING GOAL: Avoid chained assignment, use .loc, get boolean logic right.
"""

import pandas as pd


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with standardized column names.

    Expected columns: subject_id, age, sex, handedness
    """
    # BUGS:
    # - Inplace mutation of caller's frame
    # - Incorrect mapping for age column
    mapping = {
        "SubjectID": "subject_id",
        "AGE": "ag3",  # wrong mapping
        "Sex": "sex",
        "Hand": "handedness",
    }
    out = df
    out.rename(columns=mapping, inplace=True)
    return out


def filter_by_age(df: pd.DataFrame, min_age: float, max_age: float) -> pd.DataFrame:
    """Filter to inclusive [min_age, max_age] range using .loc.
    """
    # BUGS:
    # - Operator precedence without parentheses
    # - Uses iloc instead of loc for boolean mask
    mask = df["age"] >= min_age & df["age"] <= max_age
    return df.iloc[mask]


