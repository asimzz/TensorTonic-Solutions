import numpy as np

def expected_value_discrete(x: list, p: list) -> float:
    """
    Returns the expected value as a Python float.
    """
    # Write code here
    input = np.asarray(x, dtype=np.float64)
    prob = np.asarray(p, dtype=np.float64)
    ex = np.dot(input, prob)
    return ex