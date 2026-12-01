import numpy as np

def mle_normal(data: list) -> dict:
    """
    Returns the normal-distribution MLEs mu_mle and sigma_mle.
    """
    data = np.array(data)
    mu_mle = np.mean(data)
    sigma_mle = np.std(data, ddof=0)
    return {
        "mu_mle": mu_mle,
        "sigma_mle": sigma_mle
    }
