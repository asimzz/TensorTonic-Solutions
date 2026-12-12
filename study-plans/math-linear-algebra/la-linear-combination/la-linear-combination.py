import numpy as np

def linear_combination(vectors: list, coefficients: list) -> np.ndarray:
    """
    Returns the weighted sum as a float64 vector.
    """
    coefficients = np.asarray(coefficients, dtype=np.float64)
    vectors = np.asarray(vectors, dtype=np.float64)
    return coefficients @ vectors