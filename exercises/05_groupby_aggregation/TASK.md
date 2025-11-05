# Exercise 05 — Groupby/Aggregation (🔧🔧 Intermediate)

Repair `broken_groupby.py`:
- Use `pd.cut` with appropriate `right`/`include_lowest` for inclusive bins
- Keep categorical ordering for bins (not string-sorted labels)
- Ensure all bins appear, even if count is zero (fill with n=0)

## Acceptance criteria
- Tests in `test_groupby.py` pass
- Age bins are correctly ordered and inclusive

