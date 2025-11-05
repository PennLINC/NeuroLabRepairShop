"""
Guided setup script:
- Prints environment instructions
- Optionally installs pre-commit
- Generates synthetic data

Note: This script avoids invoking external package managers automatically to keep
it safe for diverse environments. It prints commands for you to run.
"""

from pathlib import Path

from generate_synthetic_data import generate_dataset


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data_dir = project_root / "data"
    print("NeuroLab Repair Shop - setup")
    print("\n1) Create environment (Python 3.11) using one of:")
    print("   conda env create -f environment.yml && conda activate neurolab-repair")
    print("   # or")
    print(
        "   python3.11 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    )
    print("\n2) Install pre-commit hooks:")
    print("   pre-commit install")
    print("\n3) Generate data (100 subjects, 500 TRs × 80 ROIs):")
    print(
        "   python scripts/generate_synthetic_data.py --output-dir data --n-subjects 100 --n-trs 500 --n-rois 80 --seed 42"
    )

    # Offer to generate immediately (useful for CI or quick start)
    print("\nGenerating data now (if not present)...")
    if not (data_dir / "demographics.csv").exists():
        generate_dataset(data_dir, n_subjects=100, n_trs=500, n_rois=80, seed=42)
        print(f"Data written to {data_dir}")
    else:
        print("Data already present; skipping generation.")


if __name__ == "__main__":
    main()
