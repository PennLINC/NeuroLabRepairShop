import numpy as np
import pandas as pd


def test_plots_do_not_error():
    from exercises.09_visualization import broken_plots as bp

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


