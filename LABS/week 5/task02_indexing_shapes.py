import numpy as np

sensor_features = np.array([
    [20.0, 45.0, 0.30],
    [24.0, 52.0, 0.55],
    [27.0, 61.0, 0.70],
    [30.0, 72.0, 0.85]
])

print(sensor_features.shape)
print(sensor_features.ndim)
print(sensor_features.size)
print(sensor_features.dtype)

first_obs = sensor_features[0]
final_vibration = sensor_features[-1, 2]
temps_1d = sensor_features[:, 0]
humidity_2d = sensor_features[:, 1:2]
first_three = sensor_features[:3]
last_two_cols = sensor_features[:, 1:]

print(first_obs)
print(final_vibration)
print(temps_1d, temps_1d.shape)
print(humidity_2d, humidity_2d.shape)
print(first_three)
print(last_two_cols)

assert temps_1d.shape == (4,)
assert humidity_2d.shape == (4, 1)

values = np.arange(1, 13)
matrix_4x3 = values.reshape(4, 3)
print(matrix_4x3)

single_feature = np.array([10, 20, 30, 40])
single_feature_2d = single_feature.reshape(4, 1)
print(single_feature.shape)
print(single_feature_2d.shape)
print(single_feature_2d)