import numpy as np
import pandas as pd


def test_motion_censor_and_impute():
    from exercises.04_data_cleaning import broken_cleaning as bc

    rng = np.random.default_rng(0)
    df = pd.DataFrame({"A": rng.normal(size=10), "B": rng.normal(size=10)})
    fd = pd.Series([0.1, 0.2, 0.6, 0.05, 0.8, 0.3, 0.2, 0.51, 0.4, 0.1])
    censored = bc.motion_censor(df, fd, fd_threshold=0.5)
    # Keep rows where fd <= 0.5: positions 0,1,3,5,6,8,9 -> 7 rows
    assert len(censored) == 7

    # Missing imputation
    df2 = df.copy()
    df2.loc[2, "A"] = np.nan
    out = bc.impute_missing_with_mean(df2)
    assert out.isna().sum().sum() == 0


def test_remove_outliers():
    from exercises.04_data_cleaning import broken_cleaning as bc

    df = pd.DataFrame({"x": [0, 0, 0, 10], "y": [1, 1, 1, -10]})
    cleaned = bc.remove_outliers(df, z_thresh=3.0)
    # The extreme row should be removed
    assert len(cleaned) == 3


