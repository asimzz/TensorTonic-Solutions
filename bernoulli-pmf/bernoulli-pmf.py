import numpy as np

def bernoulli_pmf_and_moments(x: list, p: float) -> dict:
    """
    Returns a dictionary with pmf, mean, and variance.
    """

    x = np.asarray(x, dtype=np.float64)

    # Pre-allocate an array of zeros
    pmf = np.zeros(x.shape, dtype=np.float64)

    pmf[x == 1] = p
    pmf[x == 0] = 1.0 - p

    return {"pmf": pmf, "mean": float(p), "variance": float(p * (1.0 - p))}