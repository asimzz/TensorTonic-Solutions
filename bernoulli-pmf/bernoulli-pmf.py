import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    arr = np.asarray(x, dtype=np.float64)

    valid = (arr == 0) | (arr == 1)
    pmf = np.where(valid, (p**arr) * ((1 - p) ** (1 - arr)), 0.0)

    # Theoretical mean and variance of Bernoulli(p)
    mean = float(p)
    variance = float(p * (1 - p))

    return {"pmf": pmf, "mean": mean, "variance": variance}