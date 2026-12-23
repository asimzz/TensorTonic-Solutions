import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """
    matrix = np.array(matrix, dtype=np.float64)
    
    eigenvalues = np.linalg.eigvals(matrix)
    
    real_eigenvalues = np.real(eigenvalues).astype(np.float64)
    
    return np.sort(real_eigenvalues)