import importlib.util
from pathlib import Path
import time


def _load(rel_path: str, module_name: str):
    root = Path(__file__).resolve().parents[2]
    path = root / rel_path
    spec = importlib.util.spec_from_file_location(module_name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)  # type: ignore[attr-defined]
    return module


def test_run_parallel_returns_in_order():
    bp = _load("exercises/12_parallel_processing/broken_parallel.py", "broken_parallel")

    subs = [f"sub-{i:03d}" for i in range(1, 7)]

    def echo(x: str) -> str:
        time.sleep(0.01)
        return x

    out = bp.run_parallel(subs, worker=echo, n_jobs=2)
    assert out == subs
