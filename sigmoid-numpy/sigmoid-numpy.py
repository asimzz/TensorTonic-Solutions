import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    if x == 0:
        return 0.5
    else:
        arr = np.asarray(x, dtype=np.float64)
        sigma = 1/(1+ np.exp(-arr))
        return sigma