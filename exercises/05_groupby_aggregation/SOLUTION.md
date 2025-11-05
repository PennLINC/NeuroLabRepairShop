# Solution — Exercise 05 (Groupby/Aggregation)

Fixes:
- `pd.cut(demo_df['age'], bins=bin_edges, right=False, include_lowest=True)`
- Keep categorical order with `ordered=True` and use categories for grouping
- Reindex aggregation to include empty bins; fill counts with 0

