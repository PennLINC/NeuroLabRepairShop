"""
Exercise 04 (🔧🔧 Intermediate)

Data cleaning pipeline: motion censoring, outlier removal, missing values.

# LEARNING GOAL: Correct thresholds, avoid inplace pitfalls, and careful indexing.
"""

import numpy as np
import pandas as pd


def motion_censor(bold_df: pd.DataFrame, fd: pd.Series, fd_threshold: float = 0.5) -> pd.DataFrame:
    """Censor timepoints with FD above threshold (Power et al., 2014-inspired).

    Returns a new DataFrame with offending rows removed.
    """
    # BUGS:
    # - Treats threshold as percentage (50) instead of mm (0.5)
    # - Inplace row drop on caller's object
    if not isinstance(fd, pd.Series) or len(fd) != len(bold_df):
        raise ValueError("fd must be a Series aligned with bold_df")
    mask = fd <= (fd_threshold * 100)  # wrong units
    out = bold_df
    out = out[mask]
    return out


def remove_outliers(df: pd.DataFrame, z_thresh: float = 3.0) -> pd.DataFrame:
    """Row-wise outlier removal by z-scoring each column and dropping rows exceeding z_thresh.
    """
    # BUGS:
    # - Uses population std with ddof=0 for small samples
    # - Naively compares absolute values without broadcasting correctness
    z = (df - df.mean()) / df.std(ddof=0)
    keep = (np.abs(z) < z_thresh).all
    return df[keep]


def impute_missing_with_mean(df: pd.DataFrame) -> pd.DataFrame:
    """Impute NaNs with column means and return a new frame.
    """
    # BUGS:
    # - inplace=True returns None and mutates caller unexpectedly
    imputed = df.copy()
    imputed = imputed.fillna(value=imputed.mean(), inplace=True)
    return imputed


