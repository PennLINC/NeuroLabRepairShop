"""
Exercise 08 (🔧🔧 Advanced-lite)

Data validation: QC checks and schema validation for demographics.

# LEARNING GOAL: Add assertions for ranges, uniqueness, and sanity checks.
"""

import pandas as pd


def validate_demographics(demo_df: pd.DataFrame) -> None:
    """Raise AssertionError if any QC criteria fail.

    Expected columns: subject_id, age, sex, handedness, FD_mean, FD_max
    """
    # BUGS:
    # - No checks implemented
    # - Age range unchecked; FD may be negative; duplicates allowed
    # - Sex/handedness values unconstrained
    return None


