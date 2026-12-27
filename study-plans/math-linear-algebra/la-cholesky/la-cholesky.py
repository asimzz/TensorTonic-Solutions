import numpy as np

def cholesky_decompose(A: list):
    """
    Returns a float64 lower-triangular array, or None.
    """
    A = np.asarray(A, dtype=float)
    n = A.shape[0]

    if not np.allclose(A, A.T):
        raise ValueError("Matrix must be symmetric")

    L = np.zeros((n, n))

    for i in range(n):
        for j in range(i + 1):

            s = np.dot(L[i, :j], L[j, :j])

            if i == j:
                value = A[i, i] - s

                if value <= 0:
                    return None

                L[i, j] = np.sqrt(value)

            else:
                L[i, j] = (A[i, j] - s) / L[j, j]

    return L