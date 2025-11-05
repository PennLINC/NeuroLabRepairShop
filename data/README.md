# Dataset: Synthetic Developmental fMRI

This folder is populated by `scripts/generate_synthetic_data.py`.

## Contents
- `demographics.csv`: subject-level metadata
  - `subject_id`: `sub-001` … `sub-100`
  - `age`: 8–17 years (continuous)
  - `sex`: F/M
  - `handedness`: R/L
  - `FD_mean`, `FD_max`: framewise displacement (motion) metrics
- `behavioral_scores.csv`: cognitive measures
  - `working_memory`, `inhibitory_control`, `attention`
- `timeseries/`
  - `sub-XXX_bold.csv`: 500 × 80 BOLD timepoints × ROIs per subject

## Neuroscience context
- Signals mimic resting-state BOLD with low-frequency autocorrelation (0.01–0.1 Hz-like),
  plus subject-specific motion spikes.
- ROI list spans cortical and subcortical systems (e.g., DLPFC, ACC, amygdala, hippocampus).
- A mild developmental effect is injected: age-modulated coupling between prefrontal
  cortex and amygdala (often studied in emotion regulation), producing age-related trends
  in functional connectivity.
- Motion metrics (FD) can be used for censoring following practices inspired by
  Power et al., 2014 (e.g., thresholds like FD > 0.5 mm).

## Reproducibility
- Data are generated deterministically with a seed (default 42).
- You can vary the number of subjects/ROIs/TRs via CLI args.

## Usage
- Use `demographics.csv` and `behavioral_scores.csv` for subject-level analyses.
- Use `timeseries/sub-XXX_bold.csv` to compute ROI × ROI correlations and trajectories.

Note: These data are synthetic and for educational purposes only.

