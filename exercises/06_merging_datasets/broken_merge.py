"""
Exercise 06 (🔧🔧 Intermediate)

Merging datasets: join timeseries-derived metrics with demographics and behavior.

# LEARNING GOAL: Merge types, duplicate keys, suffix collisions, index safety.
"""

import pandas as pd


def merge_subject_metrics(
    metrics_df: pd.DataFrame, demographics_df: pd.DataFrame, behavioral_df: pd.DataFrame
) -> pd.DataFrame:
    """Merge on subject_id with correct join types and suffix handling.
    """
    # BUGS:
    # - Inner joins drop subjects; prefer left join from metrics
    # - Missing suffixes causes column collisions
    # - Merges on index instead of column
    left = metrics_df.set_index("subject_id")
    demo = demographics_df.set_index("subject_id")
    beh = behavioral_df.set_index("subject_id")
    out = left.merge(demo, how="inner", left_index=True, right_index=True)
    out = out.merge(beh, how="inner", left_index=True, right_index=True)
    return out.reset_index()


