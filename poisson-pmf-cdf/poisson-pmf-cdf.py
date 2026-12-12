import math

def poisson_pmf_cdf(lam: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    
    pmf = (lam ** k) * math.exp(-lam) / math.factorial(k)

    cdf = sum(
        (lam ** i) * math.exp(-lam) / math.factorial(i)
        for i in range(k + 1)
    )

    return {"pmf": pmf, "cdf": cdf}