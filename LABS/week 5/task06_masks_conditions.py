import numpy as np

MIN_CONFIDENCE = 0.0
MAX_CONFIDENCE = 1.0
REVIEW_THRESHOLD = 0.80

confidence_scores = np.array([0.94, 0.79, -0.10, 0.88, 1.20, 0.63, 0.81])

valid_mask = (confidence_scores >= MIN_CONFIDENCE) & (confidence_scores <= MAX_CONFIDENCE)
valid_scores = confidence_scores[valid_mask]
valid_count = valid_scores.size
invalid_count = confidence_scores.size - valid_count

print(confidence_scores)
print(valid_mask)
print(valid_scores)
print(valid_count)
print(invalid_count)

labels = np.where(valid_scores < REVIEW_THRESHOLD, "review", "accepted")
print(labels)

mean_valid = valid_scores.mean()
accepted_count = np.sum(labels == "accepted")
review_count = np.sum(labels == "review")
accepted_share = accepted_count / valid_count

print(f"{mean_valid:.4f}")
print(accepted_count)
print(review_count)
print(f"{accepted_share:.2%}")

boundary_tests = np.array([0.0, 0.80, 1.0, -0.01, 1.01])
b_valid_mask = (boundary_tests >= MIN_CONFIDENCE) & (boundary_tests <= MAX_CONFIDENCE)
b_valid = boundary_tests[b_valid_mask]
b_labels = np.where(b_valid < REVIEW_THRESHOLD, "review", "accepted")
print(boundary_tests)
print(b_valid_mask)
print(b_valid)
print(b_labels)