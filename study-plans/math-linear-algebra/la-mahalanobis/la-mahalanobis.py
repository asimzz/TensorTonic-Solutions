import numpy as np

def mahalanobis_distance(x: list, mean: list, cov: list) -> float:
    """
    Returns the Mahalanobis distance as a Python float.
    """
    diff = np.asarray(x, dtype=float) - np.asarray(mean, dtype=float)
    z = np.linalg.solve(np.asarray(cov, dtype=float), diff)
    return float(np.sqrt(diff @ z))