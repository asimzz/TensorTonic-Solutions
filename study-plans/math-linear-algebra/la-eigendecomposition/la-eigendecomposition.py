import numpy as np

def eigendecompose(A: list) -> dict:
    """
    Returns sorted float64 eigenvalues and eigenvectors in a dictionary.
    """
    A = np.array(A, dtype=np.float64)
    
    eigenvalues, eigenvectors = np.linalg.eig(A)
    
    sorted_indices = np.argsort(np.abs(eigenvalues))[::-1]
    sorted_eigenvalues = eigenvalues[sorted_indices]
    sorted_eigenvectors = eigenvectors[:, sorted_indices]
    
    norms = np.linalg.norm(sorted_eigenvectors, axis=0)
    normalized_eigenvectors = sorted_eigenvectors / norms
    
    return {
        "eigenvalues": sorted_eigenvalues.tolist(),
        "eigenvectors": normalized_eigenvectors.tolist()
    }