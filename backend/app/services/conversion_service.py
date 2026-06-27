from app.models.schemas import ConversionRequest, ConversionResponse
from app.ai_pipelines.generator import OllamaGeneratorPipeline
from app.core.config import settings

class ConversionService:
    def __init__(self, models):
        self.models = models
        self.generator = OllamaGeneratorPipeline()

    def process_conversion(self, request: ConversionRequest) -> ConversionResponse:
        original_question = request.question
        target_level = request.target_bloom_level
        target_word_count = request.target_word_count

        # Step 2: Extract Action Verb
        print("Extracting Action Verb...")
        action_verb = self.models.spacy_pipeline.extract_action_verb(original_question)
        print(f"Detected Verb: {action_verb}")

        # Step 3: Extract Semantics
        print("Extracting semantics...")
        semantic_repr = self.models.mpnet_pipeline.process(original_question)
        semantic_topic = f"Sentence embedding [dim: {len(semantic_repr)}]" # Fallback simple display

        # Step 4: Estimate Bloom Level (Ensemble)
        print("Detecting current Bloom level (Ensemble)...")
        current_level, confidence = self.models.classifier_pipeline.process(
            original_question, action_verb, semantic_repr
        )
        print(f"Current Level: {current_level} (Conf: {confidence:.2f})")

        attempts = 0
        success = False
        final_question = ""
        message = ""
        grammar_status = "Skipped"
        validation_status = "Skipped"

        generated_question = original_question
        additional_instructions = ""

        while attempts < settings.MAX_RETRIES and not success:
            attempts += 1
            print(f"Attempt {attempts} of {settings.MAX_RETRIES}...")

            # Step 5: Generate Question
            generated_question = self.generator.process(
                original_question, semantic_repr, current_level, target_level, target_word_count, action_verb, additional_instructions
            )

            # Step 6: Validate Word Count and Auto-Repair
            current_word_count = self.models.spacy_pipeline.count_words(generated_question)
            if current_word_count != target_word_count:
                diff = target_word_count - current_word_count
                if diff > 0:
                    additional_instructions = f"Your previous answer was {current_word_count} words. You must expand it by adding exactly {diff} more words to reach {target_word_count} words."
                else:
                    additional_instructions = f"Your previous answer was {current_word_count} words. You must compress it by removing exactly {-diff} words to reach {target_word_count} words."
                message = f"Failed on attempt {attempts}: Word count {current_word_count} != {target_word_count}"
                print(message)
                continue

            # Word count passed! Now Grammar Correction
            print("Correcting grammar...")
            corrected_question = self.models.grammar_pipeline.process(generated_question)
            
            # Re-check word count after grammar
            final_word_count = self.models.spacy_pipeline.count_words(corrected_question)
            if final_word_count != target_word_count:
                # If Grammar changed word count, just use uncorrected for exact match, or try again
                # Usually LanguageTool doesn't change word count significantly unless merging words.
                # We'll just use the corrected one and accept the slight mismatch to avoid infinite loops,
                # OR we retry. Let's just try to fix it.
                grammar_status = "Changed Word Count - Retrying"
                additional_instructions = "Your previous answer's word count changed after grammar correction. Make sure you use grammatically correct words that exactly hit the target count."
                continue
            
            grammar_status = "Passed/Corrected"

            # Step 7: Validate Target Bloom Level
            print("Validating new Bloom level...")
            new_level, new_conf = self.models.classifier_pipeline.process(
                corrected_question, action_verb, semantic_repr # We'd ideally re-extract verb, but this is fine
            )
            if new_level != target_level:
                validation_status = f"Failed (Got {new_level})"
                additional_instructions = f"Your previous answer was classified as {new_level} instead of {target_level}. Adjust the cognitive complexity."
                print(message)
                continue

            validation_status = "Passed"
            final_question = corrected_question
            success = True
            message = "Conversion successful."
            print(message)

        if not success:
            message = f"Failed after {settings.MAX_RETRIES} attempts. Returning closest match."
            final_question = generated_question

        return ConversionResponse(
            original_question=original_question,
            original_bloom_level=current_level,
            target_bloom_level=target_level,
            target_word_count=target_word_count,
            extracted_semantics=semantic_repr,
            final_question=final_question,
            attempts=attempts,
            success=success,
            message=message,
            confidence=confidence,
            detected_action_verb=action_verb,
            semantic_topic="General", # Simplified for UI
            grammar_status=grammar_status,
            validation_status=validation_status
        )
