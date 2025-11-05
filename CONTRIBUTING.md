# Contributing to NeuroLab Repair Shop

Thank you for helping improve this learn-by-repair codebase. This repository is intentionally shipped with broken code and broken CI so learners can practice realistic debugging and development workflows.

## Git workflow
- Fork the repository and clone your fork.
- Create a feature branch per exercise or fix:
  - `git checkout -b fix/ex01-parse-subject-ids`
- Make small, focused commits with clear messages.
- Run `pre-commit` locally and the test suite:
  - `pre-commit run --all-files`
  - `pytest -q`
- Open a Pull Request to `main` with:
  - Summary of the bug(s) and how you fixed them
  - Screenshots of plots if relevant
  - Mention the exercise (e.g., Exercise 03) and link the corresponding issue

## Branches
- `main`: broken code for exercises, failing tests where appropriate, broken CI initially
- `solutions`: complete fixes with explanations in `SOLUTION.md` per exercise

## Code style
- Python 3.11
- Follow Black, isort, and Ruff (configured via pre-commit)
- Prefer descriptive names (e.g., `bold_timeseries_df`, not `df2_final_v3`)
- Add concise comments only when the rationale is non-obvious

## Tests
- Each exercise has pytest tests. After fixing an exercise, ensure its tests pass.
- Add regression tests if you uncover new edge cases.

## Issue labels
- `bug`, `enhancement`, `documentation`, `pair-programming`, `exercise-XX`

## Review checklist
- [ ] Tests pass locally
- [ ] Pre-commit passes locally
- [ ] Clear docstrings and comments where needed
- [ ] No large data files committed (generated at runtime)

Happy repairing!

