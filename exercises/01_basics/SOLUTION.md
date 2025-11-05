# Solution — Exercise 01 (Basics)

Fixes:
- `parse_subject_ids`:
  - Cast inputs to str, lower, strip
  - Validate prefix `sub-`, extract numeric part safely
  - Zero-pad with `f"{val:03d}"`
  - Deduplicate via set, then return `sorted(list(set))`
- `count_minors`:
  - Skip `None`/non-numeric; cast to float
  - Count strictly `< 18.0`
- `is_valid_subject_id`:
  - Ensure type is str, prefix `sub-`, numeric 3-digit tail, length check

Educational notes:
- Early validation and clear types reduce downstream bugs
- Keep return types deterministic (sorted outputs)

