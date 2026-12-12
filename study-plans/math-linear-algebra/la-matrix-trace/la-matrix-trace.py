import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a Python float.
    """
    A = np.asarray(A, dtype=np.float64)
    rows, cols = A.shape
    trace = 0
    for r in range(rows):
               trace = trace + A[r][r] 
    return trace