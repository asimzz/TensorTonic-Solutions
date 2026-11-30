import numpy as np
from scipy.stats import chi2

def chi_square_test(observed: list, expected: list) -> list:
    """
    Returns the chi-square statistic, degrees of freedom, p-value, and decision.
    """
    observed = np.array(observed)
    expected = np.array(expected)

    stat = np.sum((observed - expected) ** 2 / expected)

    df = len(observed) - 1

    p_value = chi2.sf(stat, df)

    return [stat, df, p_value, p_value < 0.05]
