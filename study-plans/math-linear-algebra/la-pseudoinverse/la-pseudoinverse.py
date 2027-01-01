import numpy as np

def pseudoinverse(A: list) -> np.ndarray:
    """
    Returns the Moore-Penrose pseudoinverse as a float64 array.
    """
    A = np.asarray(A, dtype=np.float64)
    U, s, Vt = np.linalg.svd(A, full_matrices=False)

    keep = s > 1e-10
    s_plus = np.zeros_like(s)
    s_plus[keep] = 1.0 / s[keep]

    return (Vt.T * s_plus) @ U.T