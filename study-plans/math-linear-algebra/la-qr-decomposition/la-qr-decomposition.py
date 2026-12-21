import numpy as np

def qr_decompose(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays Q and R.
    """
    matrix = np.asarray(A, dtype=np.float64)
    n = matrix.shape[1]
    Q = matrix.copy()
    R = np.zeros((n, n), dtype=np.float64)
    for k in range(n):
        R[k, k] = np.linalg.norm(Q[:, k])
        Q[:, k] /= R[k, k]
        R[k, k + 1:] = Q[:, k] @ Q[:, k + 1:]
        Q[:, k + 1:] -= np.outer(Q[:, k], R[k, k + 1:])
    return {"Q": Q, "R": R}