# NeuroLab Repair Shop

Learn Python data processing by fixing realistic neuroimaging code.

This repository simulates a developmental fMRI analysis codebase used in a busy lab. It contains 12 exercises with broken but instructive code, tests, and a (deliberately broken) CI workflow. You will generate a synthetic-yet-realistic dataset (100 subjects, 500 TRs × 80 ROIs) and progressively repair the code using real workflows and terminology.

## Quick start

1) Create and activate an environment (Python 3.11):

```bash
# Conda
conda env create -f environment.yml
conda activate neurolab-repair

# or venv + pip
python3.11 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2) Install pre-commit hooks (recommended):

```bash
pre-commit install
```

3) Generate the synthetic dataset:

```bash
python scripts/generate_synthetic_data.py --output-dir data \
  --n-subjects 100 --n-trs 500 --n-rois 80 --seed 42
```

4) Run the tests (expect failures at first):

```bash
pytest -q
```

5) Start with Exercise 01 in `exercises/01_basics` and follow `TASK.md`.

## Learning path

- 🔧 01 Basics: syntax, types, simple logic
- 🔧 02 File I/O: CSV paths, encodings, missing files
- 🔧 03 Pandas basics: columns, indexing, filtering
- 🔧🔧 04 Data cleaning: motion censoring, outliers, missing
- 🔧🔧 05 Groupby: age bins and trajectories
- 🔧🔧 06 Merging: joining timeseries-derived metrics
- 🔧🔧 07 Time series: correlations, windows, filtering
- 🔧🔧 08 Validation: QC checks and schema
- 🔧🔧 09 Visualization: trajectories and heatmaps
- 🔧🔧 10 Functions: modular ROI analysis
- 🔧🔧🔧 11 Exploratory (Jupyter): age-related connectivity
- 🔧🔧🔧 12 Parallel processing: subject-level multiprocessing

PAIR EXERCISES are marked with "👥 PAIR EXERCISE" in `TASK.md`.

## Dataset overview

Data are generated synthetically but mimic developmental BOLD data:
- 100 subjects (`sub-001`…`sub-100`) aged 8–17
- 80 ROIs (cortical and subcortical, L/R pairs)
- 500 TRs per subject; low-frequency, autocorrelated BOLD-like signals
- Motion metrics (FD_mean, FD_max), demographics, and behavioral scores

See `data/README.md` for details and neuroscience context.

## GitHub & CI

- Main branch contains broken exercises and a broken CI (`.github/workflows/tests.yml`)
- Fix CI to Python 3.11, install dependencies, and run `pytest`
- Open issues using the provided templates in `.github/ISSUE_TEMPLATE/`

## Troubleshooting

- If imports fail in tests, ensure your environment is active
- If data are missing, re-run the generator script
- If plots hang in CI, use a non-interactive backend (Agg) in your code

## License

MIT
