# Exercise 06 — Merging Datasets (🔧🔧 Intermediate)

Repair `broken_merge.py`:
- Merge metrics with demographics and behavior by `subject_id`
- Use a left join from metrics to keep all computed subjects
- Add suffixes to avoid collisions
- Merge on the column, not the index

## Acceptance criteria
- Tests in `test_merging.py` pass
- Row counts are preserved from metrics

