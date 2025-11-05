"""
Exercise 02 (🔧 Beginner)

Broken CSV reading and path handling.

# LEARNING GOAL: Robust file I/O, paths, encodings, and missing files.
"""

from pathlib import Path
from typing import Optional

import pandas as pd


def load_demographics(data_dir: Optional[Path] = None) -> pd.DataFrame:
    """Load demographics CSV from the data directory.

    Hints:
    - Join paths with Path, not string concatenation
    - Use encoding="utf-8" and dtype hints where needed
    - Raise a clear FileNotFoundError if the file is missing
    """

    if data_dir is None:
        data_dir = Path("data")

    # BUGS:
    # - Wrong delimiter
    # - Missing existence check and unclear error
    # - Accidental whitespace in filename
    demo_path = data_dir / "demographics.csv "  # trailing space is a bug
    df = pd.read_csv(demo_path, sep=";")  # wrong delimiter
    return df


def load_subject_timeseries(
    subject_id: str, data_dir: Optional[Path] = None
) -> pd.DataFrame:
    """Load timeseries CSV for a subject.

    Hint: Validate the subject_id and construct the exact filename.
    """
    if data_dir is None:
        data_dir = Path("data")

    # BUGS:
    # - Misconstructed filename
    # - Not using Path.joinpath
    # - No error if file is missing
    ts_path = Path(
        str(data_dir) + "/timeseries/" + subject_id + "_bold.cvs"
    )  # wrong extension
    return pd.read_csv(ts_path)
