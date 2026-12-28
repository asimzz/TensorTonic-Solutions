import numpy as np

def svd(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays U, s, and Vt.
    """
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    k = min(m, n)

    eigenvalues, V = np.linalg.eigh(A.T @ A)

    indices = np.argsort(eigenvalues)[::-1][:k]
    V = V[:, indices]

    U, R = np.linalg.qr(A @ V, mode="reduced")

    d = np.diag(R)
    U *= np.where(d < 0, -1, 1)
    S = np.abs(d)

    if k:
        tol = np.finfo(float).eps * max(m, n) * S.max()
        S[S <= tol] = 0

    order = np.argsort(-S, kind="stable")

    return { "U": U[:, order], "s": S[order], "Vt": V[:, order].T}

