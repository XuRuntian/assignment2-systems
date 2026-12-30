from cs336_basics.model import TransformerLM
from cs336_systems.benchmarking.config import BenchmarkConfig
from cs336_systems.config import ModelConfig

from dataclasses import asdict
class BenchmarkRunner:
    def __init__(self,
                 model_config: ModelConfig,
                 benchmark_config: BenchmarkConfig):
        
        self.model_config = model_config
        self.benchmark_config = benchmark_config
        
        self.model = TransformerLM(**asdict(self.model_config))