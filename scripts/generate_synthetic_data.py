import argparse
import os
import random
from dataclasses import dataclass
from pathlib import Path
from typing import List, Tuple

import numpy as np
import pandas as pd


ROI_BASE_NAMES: List[str] = [
    # Prefrontal / cingulate / limbic / parietal / temporal / occipital / insula / striatum / thalamus
    "DLPFC",
    "VLPFC",
    "mPFC",
    "ACC",
    "PCC",
    "OFC",
    "SMA",
    "PreSMA",
    "IFG",
    "MFG",
    "SFG",
    "Amygdala",
    "Hippocampus",
    "Caudate",
    "Putamen",
    "Pallidum",
    "Thalamus",
    "NAcc",
    "Insula",
    "TPJ",
    "IPL",
    "SPL",
    "Precuneus",
    "AngularGyrus",
    "STS",
    "MTG",
    "STG",
    "ITG",
    "Fusiform",
    "Calcarine",
    "Lingual",
    "Cuneus",
    "LOC",
    "MOC",
    "A1",
    "V1",
    "dmPFC",
    "vmPFC",
    "dACC",
    "pInsula",
]


def generate_roi_names(n_rois: int) -> List[str]:
    hemispheres = ["L", "R"]
    roi_names: List[str] = []
    i = 0
    while len(roi_names) < n_rois:
        base = ROI_BASE_NAMES[i % len(ROI_BASE_NAMES)]
        for hemi in hemispheres:
            if len(roi_names) < n_rois:
                roi_names.append(f"{base}_{hemi}")
        i += 1
    return roi_names


@dataclass
class Subject:
    subject_id: str
    age: float
    sex: str
    handedness: str
    fd_mean: float
    fd_max: float


def set_seed(seed: int) -> None:
    random.seed(seed)
    np.random.seed(seed)


def ar1_timeseries(n_trs: int, phi: float, noise_sd: float) -> np.ndarray:
    x = np.zeros(n_trs)
    eps = np.random.normal(0.0, noise_sd, size=n_trs)
    for t in range(1, n_trs):
        x[t] = phi * x[t - 1] + eps[t]
    return x


def generate_subjects(n_subjects: int) -> List[Subject]:
    subjects: List[Subject] = []
    for idx in range(1, n_subjects + 1):
        subject_id = f"sub-{idx:03d}"
        age = np.round(np.random.uniform(8, 17) + np.random.normal(0, 0.3), 2)
        sex = random.choice(["F", "M"])
        handedness = random.choices(["R", "L"], weights=[0.9, 0.1])[0]
        fd_mean = max(0.05, np.random.gamma(shape=1.5, scale=0.1))
        fd_max = fd_mean + abs(np.random.normal(0.2, 0.1))
        subjects.append(
            Subject(
                subject_id, float(age), sex, handedness, float(fd_mean), float(fd_max)
            )
        )
    return subjects


def generate_timeseries_for_subject(
    subject: Subject, n_trs: int, roi_names: List[str]
) -> pd.DataFrame:
    # Shared low-frequency component (e.g., physiological/global signal)
    shared = ar1_timeseries(n_trs, phi=0.98, noise_sd=0.05)
    base_phi = 0.4

    timeseries = {}
    for roi in roi_names:
        phi = np.clip(np.random.normal(base_phi, 0.05), 0.2, 0.6)
        roi_signal = ar1_timeseries(n_trs, phi=phi, noise_sd=0.5)
        timeseries[roi] = 0.3 * shared + roi_signal

    # Developmental effect: age-modulated coupling between prefrontal and amygdala
    age_z = (subject.age - 8.0) / (17.0 - 8.0)
    coupling = 0.2 + 0.3 * age_z  # stronger coupling with age
    for hemi in ("L", "R"):
        pfc = f"DLPFC_{hemi}"
        amg = f"Amygdala_{hemi}"
        if pfc in timeseries and amg in timeseries:
            p = np.random.uniform(0.15, 0.3)
            timeseries[pfc] = timeseries[pfc] + coupling * p * timeseries[amg]
            timeseries[amg] = timeseries[amg] + coupling * (1 - p) * timeseries[pfc]

    # Motion spikes proportional to FD
    n_spikes = int(np.clip(np.random.poisson(lam=subject.fd_mean * 10), 0, 10))
    if n_spikes > 0:
        spike_idx = np.random.choice(np.arange(n_trs), size=n_spikes, replace=False)
        for roi in roi_names:
            timeseries[roi][spike_idx] += np.random.normal(3.0, 0.5, size=n_spikes)

    bold_df = pd.DataFrame(timeseries)
    return bold_df


def write_timeseries(output_dir: Path, subject: Subject, bold_df: pd.DataFrame) -> None:
    ts_dir = output_dir / "timeseries"
    ts_dir.mkdir(parents=True, exist_ok=True)
    out_path = ts_dir / f"{subject.subject_id}_bold.csv"
    bold_df.to_csv(out_path, index=False)


def write_demographics(output_dir: Path, subjects: List[Subject]) -> None:
    demo = pd.DataFrame(
        [
            {
                "subject_id": s.subject_id,
                "age": s.age,
                "sex": s.sex,
                "handedness": s.handedness,
                "FD_mean": s.fd_mean,
                "FD_max": s.fd_max,
            }
            for s in subjects
        ]
    )
    demo.to_csv(output_dir / "demographics.csv", index=False)


def write_behavioral(output_dir: Path, subjects: List[Subject]) -> None:
    # Working memory and inhibitory control with modest age trends and noise
    rows = []
    for s in subjects:
        age_z = (s.age - 8.0) / (17.0 - 8.0)
        wm = 70 + 20 * age_z + np.random.normal(0, 5)  # increases with age
        ic = 65 + 18 * age_z + np.random.normal(0, 6)  # increases with age
        attn = 60 + 10 * age_z + np.random.normal(0, 7)
        rows.append(
            {
                "subject_id": s.subject_id,
                "working_memory": round(float(wm), 2),
                "inhibitory_control": round(float(ic), 2),
                "attention": round(float(attn), 2),
            }
        )
    beh = pd.DataFrame(rows)
    beh.to_csv(output_dir / "behavioral_scores.csv", index=False)


def generate_dataset(
    output_dir: Path, n_subjects: int, n_trs: int, n_rois: int, seed: int
) -> Tuple[List[Subject], List[str]]:
    set_seed(seed)
    output_dir.mkdir(parents=True, exist_ok=True)
    roi_names = generate_roi_names(n_rois)
    subjects = generate_subjects(n_subjects)
    for s in subjects:
        bold_df = generate_timeseries_for_subject(s, n_trs, roi_names)
        write_timeseries(output_dir, s, bold_df)
    write_demographics(output_dir, subjects)
    write_behavioral(output_dir, subjects)
    return subjects, roi_names


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate synthetic developmental fMRI dataset."
    )
    parser.add_argument("--output-dir", type=str, default="data")
    parser.add_argument("--n-subjects", type=int, default=100)
    parser.add_argument("--n-trs", type=int, default=500)
    parser.add_argument("--n-rois", type=int, default=80)
    parser.add_argument("--seed", type=int, default=42)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    out_dir = Path(args.output_dir)
    print(
        f"Generating data in '{out_dir}' (subjects={args.n_subjects}, TRs={args.n_trs}, ROIs={args.n_rois}, seed={args.seed})"
    )
    generate_dataset(out_dir, args.n_subjects, args.n_trs, args.n_rois, args.seed)
    print("Done.")


if __name__ == "__main__":
    main()
