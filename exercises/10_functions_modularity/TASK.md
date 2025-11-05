# Exercise 10 — Functions & Modularity (🔧🔧 Intermediate)

Refactor `broken_modularity.py`:
- Add validation and clear errors if ROI missing
- Factor out a private helper to compute summary stats
- Return a stable schema: `{"roi": str, "mean": float, "std": float}`

## Acceptance criteria
- Tests in `test_modularity.py` pass
- No hidden global state; pure functions

