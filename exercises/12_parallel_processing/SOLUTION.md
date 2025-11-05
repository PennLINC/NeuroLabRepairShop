# Solution — Exercise 12 (Parallel Processing)

Fixes:
- Add `if __name__ == "__main__":` guard for any script entrypoint
- Accept a pickleable `worker` and default to a top-level function
- Use `pool.map(worker, subject_ids, chunksize=max(1, len(subject_ids)//(n_jobs*4)))`

