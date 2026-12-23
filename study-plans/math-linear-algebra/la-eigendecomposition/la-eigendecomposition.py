import numpy as np

def eigendecompose(A: list) -> dict:
    """
    Returns sorted float64 eigenvalues and eigenvectors in a dictionary.
    """
    A = np.array(A, dtype=np.float64)
    
    eigenvalues, eigenvectors = np.linalg.eig(A)
    
    sorted_indices = np.argsort(np.abs(eigenvalues))[::-1]
    
    
    return {
        "eigenvalues": eigenvalues[sorted_indices],
        "eigenvectors": eigenvectors[sorted_indices]
    }