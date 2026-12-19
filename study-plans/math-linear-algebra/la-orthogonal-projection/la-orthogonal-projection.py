import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    """
    Returns the float64 projector onto the column space of A.
    """
    A = np.asarray(A, dtype=np.float64)
    Q, _ = np.linalg.qr(A, mode="reduced")
    return Q @ Q.T