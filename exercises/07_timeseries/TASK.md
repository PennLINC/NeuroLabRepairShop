# Exercise 07 — Time Series (🔧🔧 Intermediate)

Repair `broken_timeseries.py`:
- `roi_correlation_matrix`: compute column-wise correlations; set diag to 1; handle NaNs
- `fisher_z_transform`: apply only to off-diagonal and clip r to (-0.999999, 0.999999)

## Acceptance criteria
- Tests in `test_timeseries.py` pass
- Symmetric matrices with ones on the diagonal

