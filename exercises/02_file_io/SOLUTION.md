# Solution — Exercise 02 (File I/O)

Fixes:
- Use `Path(data_dir) / 'demographics.csv'`
- `pd.read_csv(..., encoding='utf-8')`
- Check existence and raise clear `FileNotFoundError` with path
- Timeseries: filename is `timeseries/sub-XXX_bold.csv` (not `.cvs`)
- Validate subject_id with a helper (e.g., from Exercise 01)

