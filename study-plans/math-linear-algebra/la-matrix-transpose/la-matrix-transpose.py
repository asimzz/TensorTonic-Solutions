import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transpose as a float64 array.
    """
    A = np.asarray(A, dtype=np.float64)
    rows, cols = A.shape
    B = np.zeros((cols, rows), dtype=np.float64)
    
    for r in range(rows):
        for c in range(cols):
            B[c, r] = A[r, c]
    return B