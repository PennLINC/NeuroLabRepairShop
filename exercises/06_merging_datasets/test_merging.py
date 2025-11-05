import pandas as pd


def test_merge_subject_metrics():
    from exercises.06_merging_datasets import broken_merge as bm

    metrics = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-002", "sub-003"],
            "mean_connectivity": [0.1, 0.2, 0.15],
        }
    )
    demo = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-002", "sub-003", "sub-004"],
            "age": [10, 12, 14, 16],
        }
    )
    beh = pd.DataFrame(
        {
            "subject_id": ["sub-001", "sub-003", "sub-004"],
            "working_memory": [80, 85, 90],
        }
    )
    merged = bm.merge_subject_metrics(metrics, demo, beh)
    assert set(merged["subject_id"]) == {"sub-001", "sub-002", "sub-003"}
    assert "age" in merged.columns and "working_memory" in merged.columns


