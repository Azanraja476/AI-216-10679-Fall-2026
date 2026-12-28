import numpy as np

temperatures_c = [0.0, 10.0, 22.5, 30.0, 40.0]

temps_f_loop = []
for c in temperatures_c:
    temps_f_loop.append((c * 9 / 5) + 32)

temps_c_arr = np.array(temperatures_c)
temps_f_vec = (temps_c_arr * 9 / 5) + 32

print(temps_f_loop)
print(temps_f_vec)
print(np.allclose(temps_f_loop, temps_f_vec))

base_scores = np.array([0.70, 0.82, 0.91, 0.77])
score_adjustments = np.array([0.03, -0.02, 0.01, 0.05])

adjusted_scores = base_scores + score_adjustments
print(adjusted_scores)
print(adjusted_scores.min())
print(adjusted_scores.max())
print(round(adjusted_scores.mean(), 4))

pixels = np.array([0, 64, 128, 255], dtype=np.uint8)
print(pixels.dtype)

pixels_float = pixels.astype(np.float64)
scaled_pixels = pixels_float / 255.0
print(np.round(scaled_pixels, 4))
print(scaled_pixels.dtype)