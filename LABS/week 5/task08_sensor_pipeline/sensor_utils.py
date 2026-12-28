import numpy as np
from sensor_utils import (
    clean_sensor_rows,
    summarize_features,
    minmax_scale,
    flag_for_review,
)


def main():
    raw_sensor_data = np.array([
        [21.0, 42.0, 0.30],
        [24.0, 51.0, 0.55],
        [-10.0, 40.0, 0.45],
        [26.0, 68.0, 0.80],
        [32.0, 110.0, 0.95],
        [28.0, 59.0, 0.72],
        [23.0, 48.0, -0.20],
        [30.0, 74.0, 1.00]
    ], dtype=float)

    cleaned_data = clean_sensor_rows(raw_sensor_data)
    stats = summarize_features(cleaned_data)
    scaled_data = minmax_scale(cleaned_data)
    review_flags = flag_for_review(cleaned_data)

    total_readings = raw_sensor_data.shape[0]
    valid_readings = cleaned_data.shape[0]
    invalid_readings = total_readings - valid_readings
    flagged_count = int(review_flags.sum())

    print(raw_sensor_data.shape)
    print(cleaned_data.shape)
    print(scaled_data.shape)
    print(total_readings)
    print(valid_readings)
    print(invalid_readings)
    print(flagged_count)
    print(np.round(stats["mean"], 4))
    print(np.round(scaled_data, 4))
    print(review_flags)


if __name__ == "__main__":
    main()