import numpy as np

features = np.array([
    [10.0, 100.0, 1.0],
    [20.0, 200.0, 2.0],
    [30.0, 300.0, 3.0],
    [40.0, 400.0, 4.0]
])

overall_mean = features.mean()
col_means = features.mean(axis=0)
row_means = features.mean(axis=1)
col_mins = features.min(axis=0)
col_maxs = features.max(axis=0)

print(overall_mean, type(overall_mean))
print(col_means, col_means.shape)
print(row_means, row_means.shape)
print(col_mins, col_mins.shape)
print(col_maxs, col_maxs.shape)

centered = features - col_means
print(centered)
print(centered.shape)
print(centered.mean(axis=0))

factors = np.array([1.0, 0.01, 10.0])
scaled_by_factors = features * factors
print(scaled_by_factors)

row_offsets = np.array([1.0, 2.0, 3.0, 4.0])
print(row_offsets.shape)

row_offsets_2d = row_offsets.reshape(4, 1)
added_matrix = features + row_offsets_2d
print(row_offsets_2d.shape)
print(added_matrix)
print(added_matrix.shape)