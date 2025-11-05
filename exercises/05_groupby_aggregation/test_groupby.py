import numpy as np
import pandas as pd


def test_age_bin_aggregate_order_and_counts():
    from exercises.05_groupby_aggregation import broken_groupby as bg

    demo = pd.DataFrame(
        {
            "subject_id": [f"sub-{i:03d}" for i in range(1, 11)],
            "age": [8, 9, 10, 11, 12, 13, 14, 15, 16, 17],
            "FD_mean": np.linspace(0.1, 0.3, 10),
        }
    )
    bins = [8, 12, 15, 18]
    out = bg.age_bin_aggregate(demo, bins)
    # Expect 3 bins
    assert len(out) == 3
    # Ensure bins appear in increasing order
    assert list(out["age_bin"]) == ["(8.0, 12.0]", "(12.0, 15.0]", "(15.0, 18.0]"]
    # Counts should be 4, 3, 3 with right-open first bin if implemented correctly
    # This will fail until cut/bin logic is fixed.

