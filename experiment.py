"""Run python experiment.py to compare two forecasts on synthetic observations."""
from statistics import mean, stdev
from math import isfinite


def compare(values, window=3):
    """Score each next observation using only earlier data, in time order."""
    if not 1 <= window < len(values) or not all(map(isfinite, values)):
        raise ValueError("Use finite observations and leave at least one for testing.")
    errors = {"Last observation": [], "Rolling mean": []}
    for i in range(window, len(values)):
        errors["Last observation"].append(abs(values[i] - values[i-1]))
        errors["Rolling mean"].append(abs(values[i] - mean(values[i-window:i])))
    return {name: mean(series) for name, series in errors.items()}


if __name__ == "__main__":
    sample = [12, 14, 13, 16, 14, 15, 17, 18, 16, 19]
    print(f"Synthetic series: mean {mean(sample):.2f}, sample SD {stdev(sample):.2f}")
    for name, score in compare(sample).items():
        print(f"{name} | mean absolute error: {score:.2f}")
