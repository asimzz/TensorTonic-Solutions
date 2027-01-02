import torch

def generator(z: torch.Tensor, W: torch.Tensor, b: torch.Tensor) -> torch.Tensor:
    """
    Returns generated samples with shape (B, D) and the dtype of z.
    """
    return torch.tanh(z @ W + b)
