# Solution — Exercise 04 (Data Cleaning)

Fixes:
- `motion_censor`: compare `fd <= 0.5` (mm), return a filtered copy
- `remove_outliers`: `z = (df - df.mean()) / df.std(ddof=1)` and `keep = (z.abs() < z_thresh).all(axis=1)`
- `impute_missing_with_mean`: `df.copy().fillna(df.mean())`

