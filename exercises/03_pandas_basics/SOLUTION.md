# Solution — Exercise 03 (Pandas Basics)

Fixes:
- `standardize_columns`:
  - Work on a copy; correct mapping to `age`
- `filter_by_age`:
  - Use parentheses: `(df['age'] >= min_age) & (df['age'] <= max_age)`
  - Use `.loc[mask]`

