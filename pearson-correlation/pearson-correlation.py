import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    arr = np.asarray(X, dtype=np.float64)
    
    centered = arr - arr.mean(axis=0)
    
    norms = np.sqrt(np.einsum('ij,ij->j', centered, centered))
    normalized = centered / norms
    
    
    return normalized.T @ normalized