import numpy as np

def dropout(
    x: list,
    p: float = 0.5,
    rng: np.random.Generator = None,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Returns (output, dropout_pattern) as NumPy arrays matching the shape of x.
    """
    x = np.array(x, dtype=float, copy=True)
    rand = rng.random(x.shape) if rng is not None else np.random.random(x.shape)
    dropout_pattern = (rand >= p) / (1.0 - p)
    output = x * dropout_pattern
    return output, dropout_pattern