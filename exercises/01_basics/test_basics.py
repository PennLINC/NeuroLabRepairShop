import sys
from pathlib import Path

import pytest


def test_parse_and_validate_subject_ids():
    from exercises.01_basics import broken_subjects as subj

    raw = ["sub-1", "Sub-002", 3, "junk", "sub-010", "sub-10", "SUB-002"]
    parsed = subj.parse_subject_ids(raw)
    assert parsed == ["sub-001", "sub-002", "sub-003", "sub-010"]
    assert subj.is_valid_subject_id("sub-001") is True
    assert subj.is_valid_subject_id("sub-01") is False
    assert subj.is_valid_subject_id(123) is False


def test_count_minors_handles_missing_and_types():
    from exercises.01_basics import broken_subjects as subj

    ages = {"sub-001": 12.5, "sub-002": None, "sub-003": "17", "sub-004": 18}
    assert subj.count_minors(ages) == 2


