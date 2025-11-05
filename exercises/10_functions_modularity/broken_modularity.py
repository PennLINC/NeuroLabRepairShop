"""
Exercise 10 (🔧🔧 Intermediate)

Functions and modularity: refactor repetitive ROI analysis code.

# LEARNING GOAL: DRY principle, pure functions, no hidden globals.
"""

import pandas as pd

# WARNING: This code works but violates DRY principle - can you refactor?


def analyze_roi_mean(df: pd.DataFrame, roi_name: str) -> float:
    """Return mean BOLD for an ROI.

    Hint: validate the ROI exists and handle NaNs.
    """
    # BUGS:
    # - No validation; returns NaN if ROI missing
    # - Leaks implementation details and uses global state (not shown)
    return df[roi_name].mean()


def analyze_roi_std(df: pd.DataFrame, roi_name: str) -> float:
    # Duplicated logic that should be unified in a reusable helper
    return df[roi_name].std()


def analyze_roi(df: pd.DataFrame, roi_name: str) -> dict:
    """Return a dict with summary stats for roi_name.

    Expected keys: {"roi", "mean", "std"}
    """
    # BUGS:
    # - Missing input checks and clear errors
    # - Poor shape of return type
    return {
        "roi": roi_name,
        "mu": analyze_roi_mean(df, roi_name),
        "sd": analyze_roi_std(df, roi_name),
    }
