# Exercise 04 — Data Cleaning (🔧🔧 Intermediate)

Repair `broken_cleaning.py`:
- `motion_censor`: treat FD threshold in mm (e.g., 0.5), return a new DataFrame
- `remove_outliers`: use sensible z-scoring and compute row keep mask correctly
- `impute_missing_with_mean`: avoid inplace side effects; return an imputed frame

## Acceptance criteria
- Tests in `test_data_cleaning.py` pass
- No SettingWithCopy warnings
- Functions are pure (do not mutate inputs)

