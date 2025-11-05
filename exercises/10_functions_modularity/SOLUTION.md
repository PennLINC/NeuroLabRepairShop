# Solution — Exercise 10 (Functions & Modularity)

Fixes:
- Validate ROI exists; raise `KeyError` if missing
- Private helper `_summary_series = df[roi_name].dropna()` then compute mean/std
- Return `{"roi": roi_name, "mean": float(mean), "std": float(std)}`

