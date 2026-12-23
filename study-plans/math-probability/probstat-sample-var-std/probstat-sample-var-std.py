import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns sample variance and standard deviation as Python floats.
    """
    n = len(x)
    mean_val = sum(x) / n
    sq_diff_sum = sum((val - mean_val) ** 2 for val in x)

    var_val = sq_diff_sum / (n - 1)
    std_val = var_val ** 0.5

    return {
        "variance": float(var_val),
        "std_dev": float(std_val),
    }