import numpy as np

def rbf_kernel_matrix(X: list, gamma: float) -> np.ndarray:
    """
    Returns the float64 pairwise RBF kernel matrix.
    """
    X = np.asarray(X, dtype=float)
    diff = X[:, None, :] - X[None, :, :]
    sq_dist = np.sum(diff ** 2, axis=-1)
    return np.exp(-gamma * sq_dist)