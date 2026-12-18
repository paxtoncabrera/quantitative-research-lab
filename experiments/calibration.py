"""Run with python -m experiments.calibration from the project root."""
from models.statistics_lab import calibration, exact_count, normal_band, sample_sd

if __name__ == "__main__":
    print(calibration([0, 1, 2, 3, 4, 5], [1, 3, 5, 7, 10, 10], 4))
    print("Sample SD", sample_sd([1, 3, 5, 7]))
    print("Normal mass within one SD", normal_band(0, 1, -1, 1))
    print("Exactly two heads in four fair flips", exact_count(4, 2, 0.5))
