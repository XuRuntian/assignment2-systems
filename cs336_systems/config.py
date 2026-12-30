from dataclasses import dataclass

@dataclass
class ModelConfig:
    vocab_size: int = 10000
    d_model: int = 768
    d_ff: int = 3072
    num_layers: int = 12
    num_heads: int = 12
    context_length: int = 512
    rope_theta: float = 10000.0