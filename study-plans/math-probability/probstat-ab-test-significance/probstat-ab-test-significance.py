from math import erfc, sqrt
from scipy.stats import norm

def ab_test(control_visitors: int, control_conversions: int, treatment_visitors: int, treatment_conversions: int, alpha: float) -> list:
    """
    Returns both rates, the z-statistic, p-value, and significance decision.
    """
    p_c = control_conversions / control_visitors
    p_t = treatment_conversions / treatment_visitors
    p_hat = (control_conversions + treatment_conversions) / (control_visitors + treatment_visitors)
    SE = sqrt(p_hat * (1 - p_hat) * (1/control_visitors + 1/treatment_visitors))
    z = (p_t - p_c) / SE
    two_sided = erfc(abs(z) / sqrt(2))
    return [p_c, p_t, z, two_sided, two_sided < alpha]
