import importlib.util
from pathlib import Path
import numpy as np
import pandas as pd


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_plots_do_not_error():
    bp = _load("exercises/09_visualization/broken_plots.py", "broken_plots")

    demo = pd.DataFrame(
        {
            "age": [10, 12, 14, 16],
            "FD_mean": [0.2, 0.15, 0.18, 0.12],
            "sex": ["F", "M", "F", "M"],
        }
    )
    ax1 = bp.plot_age_trajectory(demo, y="FD_mean")
    assert ax1 is not None

    corr = pd.DataFrame(np.eye(5), columns=list("ABCDE"), index=list("ABCDE"))
    ax2 = bp.plot_connectivity_heatmap(corr)
    assert ax2 is not None
