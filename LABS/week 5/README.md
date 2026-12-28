# Lab 05 — NumPy & Numerical Computing for AI

## Student Info
- **Name:** Azan Zarif
- **Roll No:** 10679
- **Program:** BS-AI (Abasyn University)

## Environment
- Python version: `python --version`
- NumPy version: `python -c "import numpy as np; print(np.__version__)"`

## Tasks Completed
1. `task01_array_basics.py` — List vs Array, attributes, array creation.
2. `task02_indexing_shapes.py` — 1D/2D indexing, slicing, and reshaping.
3. `task03_views_copies.py` — Views, aliases, and independent `.copy()`.
4. `task04_vectorization.py` — Loop vs vectorized conversion and `dtype`.
5. `task05_broadcasting_aggregation.py` — `axis=0` / `axis=1`, broadcasting, and shape alignment.
6. `task06_masks_conditions.py` — Boolean masks with `&` and `np.where()`.
7. `task07_feature_calculations.py` — Safe Min-Max scaling and `@` matrix multiplication.
8. `task08_sensor_pipeline/` — Modular sensor preprocessing workflow (`sensor_utils.py` & `main.py`).

## View vs Copy Explanation (Task 3)
- `b = a`: **Alias** — `b` points to the exact same object as `a`.
- `b = a[:3]`: **View** — `b` shares the same underlying memory buffer with `a`. Modifying `b` changes `a`.
- `b = a[:3].copy()`: **Copy** — `b` creates an independent array in memory. Modifying `b` does not affect `a`.

## Sensor Pipeline Design (Task 8)
- `clean_sensor_rows`: Uses a combined Boolean mask (`&`) to keep only valid rows and returns a `.copy()` so raw data is never mutated.
- `summarize_features`: Computes column-wise (`axis=0`) mean, min, and max; raises `ValueError` if empty.
- `minmax_scale`: Scales features using broadcasting; replaces zero ranges with `1.0` during division and assigns `0.0` to constant columns to avoid `NaN`/`Inf`.
- `flag_for_review`: Uses vectorized `|` to flag rows where `temperature > 27` or `vibration >= 0.70`.

### Sanity Checks Passed
- Raw data shape: `(8, 3)`
- Valid data shape: `(5, 3)`
- Invalid rows removed: `3`
- Review flags: `3 True`
- Scaled data shape: `(5, 3)`