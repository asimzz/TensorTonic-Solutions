import numpy as np

def qr_decompose(A: list) -> dict:
    """
    Returns a dictionary containing float64 arrays Q and R.
    """
    A = np.asarray(A, dtype=np.float64)
    m, n = A.shape

    Q = np.zeros((m, n))
    R = np.zeros((n, n))

    for j in range(n):
       
        v = A[:, j].astype(float).copy()

        
        for i in range(j):
            R[i, j] = np.dot(Q[:, i], A[:, j])
            v = v - R[i, j] * Q[:, i]

        # Calculate the length of the remaining vector
        R[j, j] = np.linalg.norm(v)


        # Normalize 
        Q[:, j] = v / R[j, j]

    return {"Q": Q, "R": R}