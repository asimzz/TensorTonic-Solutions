import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transpose as a float64 array.
    """
    A = np.asarray(A, dtype=np.float64)
    rows, cols = A.shape
    return A.ravel().reshape(cols, rows, order="F")