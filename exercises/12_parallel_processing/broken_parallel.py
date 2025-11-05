"""
Exercise 12 (🔧🔧🔧 Advanced)

Parallel processing of subject-level analyses (multiprocessing).

# LEARNING GOAL: Use spawn-safe code on macOS, avoid pickling closures, choose chunk sizes.
"""

from multiprocessing import Pool
from typing import Callable, Iterable, List


def _analyze_subject(subject_id: str) -> str:
    # Placeholder for a CPU-bound per-subject computation
    # BUG: Not parameterized; real analysis should accept a function/args
    return subject_id


def run_parallel(
    subject_ids: Iterable[str],
    worker: Callable[[str], str] | None = None,
    n_jobs: int = 2,
) -> List[str]:
    """Run subject-level worker across processes and return results.

    Hints:
    - On macOS (spawn), guard with if __name__ == "__main__"
    - Worker must be top-level (pickleable)
    - Consider chunk sizes for large lists
    """
    # BUGS:
    # - Missing __main__ guard (causes freeze on Windows/macOS)
    # - Ignores provided worker
    with Pool(processes=n_jobs) as pool:
        results = pool.map(_analyze_subject, list(subject_ids))
    return results
