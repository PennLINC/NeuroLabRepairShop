# Solution — Exercise 06 (Merging)

Fixes:
- Left join from metrics: `metrics_df.merge(demographics_df, on='subject_id', how='left')`
- Then merge behavior with suffixes: `.merge(behavioral_df, on='subject_id', how='left', suffixes=('', '_beh'))`
- Avoid index-based merges; keep `subject_id` as a column

