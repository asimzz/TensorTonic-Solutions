import numpy as np

def pca_project(X: list, n_components: int) -> np.ndarray:
    """
    Returns the projected samples as a float64 array.
    """
    X = np.asarray(X, dtype=float)
    Xc = X - X.mean(axis=0)
    C = Xc.T @ Xc / (len(X) - 1)
    _, vecs = np.linalg.eigh(C)
    return Xc @ vecs[:, ::-1][:, :n_components]