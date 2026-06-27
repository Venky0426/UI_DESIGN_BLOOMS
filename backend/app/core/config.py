import os

class Settings:
    PROJECT_NAME: str = "Bloom's Taxonomy Conversion API"
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_MODEL: str = os.getenv("OLLAMA_MODEL", "qwen2.5:1.5b")
    
    DEBERTA_MODEL_NAME: str = "cross-encoder/nli-deberta-v3-large"
    SENTENCE_TRANSFORMER_MODEL: str = "sentence-transformers/all-mpnet-base-v2"
    
    MAX_RETRIES: int = 5

settings = Settings()
