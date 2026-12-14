import numpy as np

def matrix_rank(A: list) -> int:
    """
    Returns the numerical rank as a Python integer.
    """
    A = np.asarray(A, dtype=np.float64)
    S = np.linalg.svd(A, compute_uv=False)
    tol = S.max() * max(A.shape) * np.finfo(np.float64).eps
    
    return int(np.count_nonzero(S > tol))