import numpy as np

def svd(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays U, s, and Vt.
    """
    A = np.asarray(A, dtype=float)
    m, n = A.shape

    if m < n:
        result = svd(A.T)
        return {
        "U": np.array(result["Vt"]).T.tolist(),
        "s": result["s"],
        "Vt": np.array(result["U"]).T.tolist()
        }

    eigenvalues, V = np.linalg.eigh(A.T @ A)
    V = V[:, ::-1]

    U = A @ V
    S = np.linalg.norm(U, axis=0)

    tol = np.finfo(float).eps * max(m, n) * S.max()

    if np.any(S <= tol):
        U, R = np.linalg.qr(U, mode="reduced")
        d = np.diag(R)
        U *= np.where(d < 0, -1, 1)
        S = np.abs(d)
        S[S <= tol] = 0
    else:
        U /= S

    order = np.argsort(-S, kind="stable")

    return {
    "U": U[:, order].tolist(),
    "s": S[order].tolist(),
    "Vt": V[:, order].T.tolist()
    }


