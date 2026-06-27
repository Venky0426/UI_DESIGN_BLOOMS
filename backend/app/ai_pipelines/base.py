import gc
import torch
from abc import ABC, abstractmethod

class BasePipeline(ABC):
    def __init__(self):
        self.model = None
        self.tokenizer = None

    @abstractmethod
    def load_model(self):
        """Load model into memory."""
        pass

    def unload_model(self):
        """Unload model from memory to free up RAM."""
        if self.model is not None:
            del self.model
            self.model = None
        if self.tokenizer is not None:
            del self.tokenizer
            self.tokenizer = None
        
        gc.collect()
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    @abstractmethod
    def process(self, *args, **kwargs):
        """Execute the pipeline task."""
        pass
