import numpy as np

def whiten(X: list) -> np.ndarray:
    """
    Returns the whitened samples as a float64 array.
    """
    X = np.asarray(X, dtype=float)
    Xc = X - X.mean(axis=0)
    C = Xc.T @ Xc / (len(X) - 1)

    vals, vecs = np.linalg.eigh(C)
    vals, vecs = vals[::-1], vecs[:, ::-1]

    rows = np.argmax(np.abs(vecs), axis=0)
    vecs = vecs * np.sign(vecs[rows, np.arange(len(vals))])

    scale = np.zeros_like(vals)
    keep = vals > 1e-10
    scale[keep] = 1 / np.sqrt(vals[keep])

    return Xc @ vecs * scale