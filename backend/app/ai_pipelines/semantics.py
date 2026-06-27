from sentence_transformers import SentenceTransformer
from app.ai_pipelines.base import BasePipeline
from app.core.config import settings

class SemanticsPipeline(BasePipeline):
    def load_model(self):
        print(f"Loading SentenceTransformer model...")
        self.model = SentenceTransformer(settings.SENTENCE_TRANSFORMER_MODEL, device="cpu")

    def process(self, text: str) -> str:
        self.load_model()
        # MPNet produces a dense vector. We will extract it and format it as a string
        # representation to satisfy the pipeline requirement.
        embedding = self.model.encode(text)
        self.unload_model()
        
        # Returning a simplified representation for the LLM prompt.
        # Passing a 768-dimensional float array to an LLM will consume a massive amount of context.
        # Instead, we will return a summary string of the vector's characteristics.
        vector_summary = f"Dense Vector Representation [Dim: {len(embedding)}, Magnitude: {sum(abs(embedding)):.2f}]"
        
        return vector_summary
