# Exercise 08 — Data Validation (🔧🔧 Advanced-lite)

Add missing QC checks in `broken_validation.py`:
- Assert required columns are present
- Age in [8, 17.5] and not null
- FD_mean >= 0 and FD_max >= FD_mean
- Unique `subject_id` values
- Sex in {F, M}; handedness in {R, L}

## Acceptance criteria
- Tests in `test_validation.py` pass
- Clear error messages when checks fail

