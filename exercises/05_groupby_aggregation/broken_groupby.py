"""
Exercise 05 (🔧🔧 Intermediate)

Groupby/aggregation to analyze developmental trajectories by age bins.

# LEARNING GOAL: Correct bin edges, category ordering, and weighted means.
"""

import pandas as pd


def age_bin_aggregate(demo_df: pd.DataFrame, bin_edges) -> pd.DataFrame:
    """Bin ages and compute mean FD_mean per bin.

    Returns a DataFrame with columns: age_bin, n, FD_mean
    """
    # BUGS:
    # - right=True puts upper edge inclusive incorrectly for our definition
    # - categories are unsorted strings
    # - aggregation drops empty bins silently
    cats = pd.cut(demo_df["age"], bins=bin_edges, right=True, include_lowest=True)
    demo_df = demo_df.copy()
    demo_df["age_bin"] = cats.astype(str)
    agg = (
        demo_df.groupby("age_bin")
        .agg(n=("subject_id", "count"), FD_mean=("FD_mean", "mean"))
        .reset_index()
    )
    return agg


