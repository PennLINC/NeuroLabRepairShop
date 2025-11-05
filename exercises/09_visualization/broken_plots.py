"""
Exercise 09 (🔧🔧 Intermediate)

Visualization: developmental trajectories and connectivity heatmaps.

# LEARNING GOAL: Align labels, set consistent scales, and avoid interactive backends in CI.
"""

from typing import Optional

import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Use non-interactive backend for tests/CI
matplotlib.use("Agg")


def plot_age_trajectory(
    demo_df: pd.DataFrame, y: str = "FD_mean", ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """Scatter + LOWESS-like smoothing of a metric vs. age.

    Hint: label axes; set reasonable x-limits (8–17.5); avoid overlapping legends.
    """
    # BUGS:
    # - Wrong column names; missing labels; legend overlaps; no limits
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 4))
    sns.scatterplot(data=demo_df, x="ages", y=y, hue="sexx", ax=ax)
    sns.regplot(data=demo_df, x="age", y=y, scatter=False, lowess=True, ax=ax)
    return ax


def plot_connectivity_heatmap(
    corr_df: pd.DataFrame, ax: Optional[plt.Axes] = None
) -> plt.Axes:
    """Plot ROI × ROI correlation heatmap with symmetric colormap and proper ticks."""
    # BUGS:
    # - Color scale asymmetric; rotated labels misaligned
    if ax is None:
        _, ax = plt.subplots(figsize=(5, 4))
    sns.heatmap(corr_df, vmin=-0.3, vmax=0.8, cmap="viridis", ax=ax)
    ax.set_xticklabels(ax.get_xticklabels(), rotation=90, ha="right")
    return ax
