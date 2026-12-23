import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns mean, median, and mode as Python floats in a dictionary.
    """
    n = len(x)

    # Mean
    mean_val = sum(x) / n

    # Median
    sorted_x = sorted(x)
    mid = n // 2
    if n % 2 == 1:
        median_val = sorted_x[mid]
    else:
        median_val = (sorted_x[mid - 1] + sorted_x[mid]) / 2

    # Mode
    counts = {}
    for num in x:
        counts[num] = counts.get(num, 0) + 1

    max_count = max(counts.values())
    mode_val = min(num for num, count in counts.items() if count == max_count)

    return {
        "mean": float(mean_val),
        "median": float(median_val),
        "mode": float(mode_val),
    }