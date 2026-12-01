import numpy as np

def mle_normal(data: list) -> dict:
    """
    Returns the normal-distribution MLEs mu_mle and sigma_mle.
    """
    data_arr = np.asarray(data, dtype=np.float64)
    n = data_arr.size
    mu_mle = data_arr.sum() / n
    diff = data_arr - mu_mle
    
    sigma_mle = np.sqrt(np.dot(diff, diff) / n)
    return {
        "mu_mle": mu_mle,
        "sigma_mle": sigma_mle
    }
