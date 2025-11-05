import importlib.util
from pathlib import Path


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_parse_and_validate_subject_ids():
    subj = _load("exercises/01_basics/broken_subjects.py", "broken_subjects")

    raw = ["sub-1", "Sub-002", 3, "junk", "sub-010", "sub-10", "SUB-002"]
    parsed = subj.parse_subject_ids(raw)
    assert parsed == ["sub-001", "sub-002", "sub-003", "sub-010"]
    assert subj.is_valid_subject_id("sub-001") is True
    assert subj.is_valid_subject_id("sub-01") is False
    assert subj.is_valid_subject_id(123) is False


def test_count_minors_handles_missing_and_types():
    subj = _load("exercises/01_basics/broken_subjects.py", "broken_subjects")

    ages = {"sub-001": 12.5, "sub-002": None, "sub-003": "17", "sub-004": 18}
    assert subj.count_minors(ages) == 2
