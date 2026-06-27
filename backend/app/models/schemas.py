from pydantic import BaseModel, Field

class ConversionRequest(BaseModel):
    question: str = Field(..., description="The original question to convert")
    target_bloom_level: str = Field(..., description="The desired Bloom's Taxonomy level (e.g., L1, L2, L3, L4, L5, L6)")
    target_word_count: int = Field(..., description="The exact number of words desired in the generated question")

class ConversionResponse(BaseModel):
    original_question: str
    original_bloom_level: str
    target_bloom_level: str
    target_word_count: int
    extracted_semantics: str
    final_question: str
    attempts: int
    success: bool
    message: str
    confidence: float
    detected_action_verb: str
    semantic_topic: str
    grammar_status: str
    validation_status: str
