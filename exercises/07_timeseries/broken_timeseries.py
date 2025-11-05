"""
Exercise 07 (🔧🔧 Intermediate)

Time series basics: correlation, windowing, simple filtering.

# LEARNING GOAL: Get axis right, handle NaNs, and apply Fisher z appropriately.
"""

import numpy as np
import pandas as pd


def roi_correlation_matrix(bold_timeseries_df: pd.DataFrame) -> pd.DataFrame:
    """Compute ROI × ROI Pearson correlations.

    Hint: corr operates over columns; ensure ROIs are columns.
    """
    # BUGS:
    # - Uses corr on rows instead of columns by transposing incorrectly
    # - Does not handle NaNs
    corr = bold_timeseries_df.T.corr()  # wrong axis
    np.fill_diagonal(corr.values, 1.5)  # nonsense diagonal
    return corr


def fisher_z_transform(corr_df: pd.DataFrame) -> pd.DataFrame:
    """Apply Fisher z transform elementwise.

    z = 0.5 * ln((1+r)/(1-r))
    """
    # BUGS:
    # - Applies z to the diagonal
    # - Fails on values outside (-1, 1)
    r = corr_df.values
    z = 0.5 * np.log((1 + r) / (1 - r))
    return pd.DataFrame(z, index=corr_df.index, columns=corr_df.columns)


