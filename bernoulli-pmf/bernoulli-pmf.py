import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    arr = np.asarray(x, dtype=np.float64)

    # Pre-allocate an array of zeros
    pmf = np.zeros(arr.shape, dtype=np.float64)

    pmf[arr == 1] = p
    pmf[arr == 0] = 1.0 - p

    return {"pmf": pmf, "mean": float(p), "variance": float(p * (1.0 - p))}