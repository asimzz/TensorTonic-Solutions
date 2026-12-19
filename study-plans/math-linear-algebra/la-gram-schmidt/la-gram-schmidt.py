import numpy as np

def gram_schmidt(vectors: list) -> np.ndarray:
    """
    Returns a float64 array whose rows form the ordered orthonormal basis.
    """
    vectors = np.asarray(vectors, dtype=np.float64)
    basis = []

    for vec in vectors:
        v = vec.copy()
        for b in basis:
            v -= np.dot(v, b) * b

        norm = np.linalg.norm(v)
        basis.append(v / norm)
    return np.array(basis, dtype=np.float64)