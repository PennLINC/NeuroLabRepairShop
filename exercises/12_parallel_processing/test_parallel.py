import sys
import time


def test_run_parallel_returns_in_order():
    from exercises.12_parallel_processing import broken_parallel as bp

    subs = [f"sub-{i:03d}" for i in range(1, 7)]

    def echo(x: str) -> str:
        time.sleep(0.01)
        return x

    out = bp.run_parallel(subs, worker=echo, n_jobs=2)
    assert out == subs


