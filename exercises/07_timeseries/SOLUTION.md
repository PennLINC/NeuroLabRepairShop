# Solution — Exercise 07 (Time Series)

Fixes:
- `roi_correlation_matrix`: `corr = bold_timeseries_df.corr()`; `np.fill_diagonal(corr.values, 1.0)`; `corr = corr.fillna(0.0)`
- `fisher_z_transform`: clip r to (-0.999999, 0.999999) and preserve diagonal as 0.0 or NaN

