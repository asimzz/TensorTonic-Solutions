import numpy as np

def least_squares(A: list, b: list) -> np.ndarray:
    """
    Returns the float64 least-squares solution vector.
    """
    Q, R = np.linalg.qr(np.asarray(A, dtype=float))
    return np.linalg.solve(R, Q.T @ np.asarray(b, dtype=float))