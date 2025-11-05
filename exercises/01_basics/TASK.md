# Exercise 01 — Basics (🔧 Beginner)

Repair `broken_subjects.py`:

- Fix `parse_subject_ids` to:
  - accept messy raw IDs (strings or ints)
  - lowercase, zero-pad to 3 digits, and deduplicate
  - return a sorted Python list
- Fix `count_minors` to properly handle `None`/non-numeric ages and count `< 18`
- Implement `is_valid_subject_id` to accept only `sub-XYZ` with XYZ numeric and len 3

## Acceptance criteria
- Tests in `test_basics.py` pass
- Functions have clear names and docstrings
- No unnecessary complexity; avoid clever one-liners

## Pair programming (optional)
PAIR EXERCISE suggestion:
- Driver: writes and runs tests, ensures edge cases
- Navigator: reviews logic, ensures readability and comments

