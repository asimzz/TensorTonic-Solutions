from scipy.stats import norm, t

def p_value_analysis(test_stat: float, dist_type: str, df: int, tail: str) -> dict:
    """
    Returns the p-value and significance classifications.
    """
    if dist_type == "z":
        dist = norm
        kwargs = {}
    elif dist_type == "t":
        dist = t
        kwargs = {"df": df}

    
    if tail == "left":
        p_val = dist.cdf(test_stat, **kwargs)
    elif tail == "right":
        p_val = 1 - dist.cdf(test_stat, **kwargs)
    elif tail == "two":
        p_val = 2 * (1 - dist.cdf(abs(test_stat), **kwargs))

    
    return {
        "p_value": float(p_val),
        "significant_at_01": bool(p_val < 0.01),
        "significant_at_05": bool(p_val < 0.05),
        "significant_at_10": bool(p_val < 0.10),
    }
