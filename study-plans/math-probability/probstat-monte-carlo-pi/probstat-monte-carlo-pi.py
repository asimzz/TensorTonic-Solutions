import numpy as np

def monte_carlo_pi(n_points: int, seed: int) -> dict:
    """
    Returns the pi estimate and its absolute error.
    """
    points = np.random.default_rng(seed).random((n_points, 2))
    inside = np.count_nonzero((points ** 2).sum(axis=1) <= 1)
    estimate = 4 * inside / n_points
    return {"estimate": estimate, "error": abs(estimate - np.pi)}
