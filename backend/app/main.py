import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.api.endpoints import router
from app.core.config import settings
from app.ai_pipelines.nlp import SpacyPipeline
from app.ai_pipelines.semantics import SemanticsPipeline
from app.ai_pipelines.classifier import BloomClassifierPipeline
from app.ai_pipelines.grammar_tool import GrammarPipeline

class ModelContainer:
    def __init__(self):
        self.spacy_pipeline = SpacyPipeline()
        self.mpnet_pipeline = SemanticsPipeline()
        self.classifier_pipeline = BloomClassifierPipeline()
        self.grammar_pipeline = GrammarPipeline()
        
        # Load them all into memory immediately
        self.spacy_pipeline.load_model()
        self.mpnet_pipeline.load_model()
        self.classifier_pipeline.load_model()
        self.grammar_pipeline.load_model()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load all models once at startup
    print("Loading all AI models into memory (Singleton)...")
    app.state.models = ModelContainer()
    print("All models loaded successfully!")
    yield
    # Unload on shutdown
    print("Shutting down and clearing memory...")
    app.state.models = None

app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Bloom's Taxonomy Conversion API is running!"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

