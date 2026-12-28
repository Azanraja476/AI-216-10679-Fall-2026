import numpy as np

feature_matrix = np.array([
    [10.0, 100.0, 5.0],
    [20.0, 150.0, 5.0],
    [30.0, 200.0, 5.0],
    [40.0, 250.0, 5.0]
])

col_mins = feature_matrix.min(axis=0)
col_maxs = feature_matrix.max(axis=0)
col_ranges = col_maxs - col_mins

print(col_mins)
print(col_maxs)
print(col_ranges)

safe_ranges = np.where(col_ranges == 0, 1.0, col_ranges)
scaled_matrix = np.where(col_ranges == 0, 0.0, (feature_matrix - col_mins) / safe_ranges)

print(scaled_matrix)
print(scaled_matrix.shape == feature_matrix.shape)
print(np.isfinite(scaled_matrix).all())

features = np.array([
    [1.0, 2.0],
    [2.0, 3.0],
    [3.0, 4.0]
])
weights = np.array([0.4, 0.6])
bias = 0.5

weighted_scores = features @ weights + bias
print(weighted_scores)
print(weighted_scores.shape)

print(features * weights)