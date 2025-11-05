import numpy as np
import pandas as pd


def test_correlation_and_fisher_z():
    from exercises.07_timeseries import broken_timeseries as bt

    rng = np.random.default_rng(0)
    df = pd.DataFrame(rng.normal(size=(20, 5)), columns=[f"R{i}" for i in range(5)])
    corr = bt.roi_correlation_matrix(df)
    assert corr.shape == (5, 5)
    # Diagonal should be 1.0 and matrix symmetric when fixed
    # Fisher z should not produce infs when clipping is added
    z = bt.fisher_z_transform(corr)
    assert z.shape == (5, 5)

