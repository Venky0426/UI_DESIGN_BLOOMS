import requests
import json
from app.core.config import settings

class OllamaGeneratorPipeline:
    def process(self, original_question: str, semantic_repr: str, current_level: str, target_level: str, word_count: int, action_verb: str, additional_instructions: str = "") -> str:
        prompt = f"""
You are an expert educator. Convert the following question into a {target_level} Bloom's Taxonomy question.
Original Question: {original_question}
Current Level: {current_level}
Target Level: {target_level}
Action Verb Context: {action_verb}
Required Exact Word Count: {word_count} words.
Semantic Context: {semantic_repr}

Ensure the new question captures the exact semantic intent of the original but transforms the cognitive requirement to {target_level}. 
The output MUST be EXACTLY {word_count} words long.
{additional_instructions}
Only output the new question text, with no preamble, no quotes, and no extra explanation.
"""
        
        payload = {
            "model": settings.OLLAMA_MODEL,
            "prompt": prompt,
            "stream": False
        }
        
        try:
            response = requests.post(f"{settings.OLLAMA_BASE_URL}/api/generate", json=payload)
            response.raise_for_status()
            data = response.json()
            return data.get("response", "").strip()
        except Exception as e:
            print(f"Error calling Ollama: {e}")
            return f"Error generating question: {str(e)}"
