import numpy as np
from scipy.stats import t

def correlation_analysis(x: list, y: list) -> dict:
    """
    Returns correlation, explained proportion, test statistic, p-value, and significance.
    """
    x_arr = np.asarray(x)
    y_arr = np.asarray(y)
    n = x_arr.size
    x_hat = x_arr.sum() / n
    y_hat = y_arr.sum() / n

    x_diff = x_arr - x_hat
    y_diff = y_arr - y_hat
    r = np.dot(x_diff, y_diff) / np.sqrt(np.dot(x_diff, x_diff) * np.dot(y_diff, y_diff))
    r_squared = r ** 2
    t_stat = (r * np.sqrt(n-2)) / np.sqrt(1-r_squared)
    df = n - 2
    p_value = float(2.0 * t.sf(np.abs(t_stat), df=df))
    return {
        "p_value": p_value,
        "r": r,
        "r_squared": r_squared,
        "significant": p_value < 0.05,
        "t_stat": t_stat,
    }
    
