import spacy
import spacy.cli

class SpacyPipeline:
    def __init__(self):
        # We can keep spacy loaded since en_core_web_sm is very small (~50MB)
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            spacy.cli.download("en_core_web_sm")
            self.nlp = spacy.load("en_core_web_sm")

    def load_model(self):
        pass # Loaded in init

    def count_words(self, text: str) -> int:
        doc = self.nlp(text)
        # Exclude punctuation from word count
        words = [token.text for token in doc if not token.is_punct and not token.is_space]
        return len(words)

    def extract_action_verb(self, text: str) -> str:
        doc = self.nlp(text)
        # Find the root verb of the sentence
        for token in doc:
            if token.pos_ == "VERB" and token.dep_ == "ROOT":
                return token.lemma_.lower()
        
        # Fallback to first verb
        for token in doc:
            if token.pos_ == "VERB":
                return token.lemma_.lower()
                
        return "none"
