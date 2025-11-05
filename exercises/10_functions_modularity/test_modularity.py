import numpy as np
import pandas as pd
import pytest


def test_analyze_roi_schema_and_validation():
    from exercises.10_functions_modularity import broken_modularity as bm

    df = pd.DataFrame({"A": [1, 2, 3, 4], "B": [2, 2, 2, 2]})
    out = bm.analyze_roi(df, "A")
    # Expected schema when fixed
    assert set(out.keys()) == {"roi", "mean", "std"}
    assert out["roi"] == "A"

    with pytest.raises(KeyError):
        bm.analyze_roi(df, "C")


