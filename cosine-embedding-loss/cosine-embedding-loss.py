import math

def cosine_embedding_loss(x1: list, x2: list, label: int, margin: float) -> float:
    """
    Returns the cosine embedding loss as a float.
    """
    pairs = list(zip(x1, x2))
    
    dot = sum(x * y for x, y in pairs)
    norm_x1 = sum(x * x for x, _ in pairs)
    norm_x2 = sum(y * y for _, y in pairs)

    cosine_sim = dot / math.sqrt(norm_x1 * norm_x2)
    
    # Compute the loss
    if label == 1:
        return 1 - cosine_sim
    else:
        return max(0, cosine_sim - margin)
        