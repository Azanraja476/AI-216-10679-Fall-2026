import numpy as np

scores_list = [65, 75, 85, 95]
scores_array = np.array(scores_list)

print(scores_list + scores_list)
print(scores_array + scores_array)
boosted_scores = scores_array + 5
print(boosted_scores)

print(scores_array)
print(type(scores_array))
print(scores_array.shape)
print(scores_array.ndim)
print(scores_array.size)
print(scores_array.dtype)

zeros_arr = np.zeros(5)
ones_arr = np.ones(5)
evens_arr = np.arange(2, 11, 2)
linspace_arr = np.linspace(0, 1, 5)

print(zeros_arr)
print(ones_arr)
print(evens_arr)
print(linspace_arr)