from dataclasses import dataclass
from typing import Literal
import torch

@dataclass
class BenchmarkConfig:
    device: str = "cuda"
    dtype: torch.dtype = torch.float32
    batch_size: int = 4
    seq_len: int = 512
    warmup_steps:int = 5
    measurement_steps: int = 10
    mode: Literal["forward", "forward_backward", "train"] = "forward"
    seed: int = 42
