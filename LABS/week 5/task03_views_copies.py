import numpy as np

readings = np.array([10, 20, 30, 40, 50])
slice_view = readings[:3]
slice_view[0] = 999

print(slice_view)
print(readings)

readings_fresh = np.array([10, 20, 30, 40, 50])
slice_copy = readings_fresh[:3].copy()
slice_copy[0] = 999

print(slice_copy)
print(readings_fresh)

matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

sub_view = matrix[:2, :2]
sub_copy = matrix[:2, :2].copy()

sub_copy[0, 0] = 888
print(matrix)

sub_view[0, 0] = 777
print(matrix)