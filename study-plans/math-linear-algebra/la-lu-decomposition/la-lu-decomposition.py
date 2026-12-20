import numpy as np

def lu_decomposition(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays L and U.
    """
    U = np.array(A, dtype=np.float64)
    n = U.shape[0]
    L = np.eye(n, dtype=np.float64)

    for k in range(n - 1):
        pivot = U[k, k]
        for i in range(k + 1, n):
            factor = U[i, k] / pivot
            L[i, k] = factor
            U[i, k:] -= factor * U[k, k:]

    return {"L": L, "U": U}