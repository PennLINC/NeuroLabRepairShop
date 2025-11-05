# Exercise 12 — Parallel Processing (🔧🔧🔧 Advanced)

Repair `broken_parallel.py`:
- Add `if __name__ == "__main__":` guard for spawn safety
- Accept a user-provided, pickleable worker function
- Use sensible chunk size and handle small n_jobs gracefully

## Acceptance criteria
- Tests in `test_parallel.py` pass
- No deadlocks/hangs on macOS with Python 3.11

