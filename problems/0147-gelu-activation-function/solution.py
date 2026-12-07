import torch
import torch.nn as nn
def GeLU(x: torch.Tensor) -> torch.Tensor:
    y = nn.GELU()
    return y(x)