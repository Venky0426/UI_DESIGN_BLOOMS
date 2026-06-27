import language_tool_python

class GrammarPipeline:
    def __init__(self):
        self.tool = None

    def load_model(self):
        print(f"Loading LanguageTool for grammar correction...")
        # Automatically downloads and starts local Java server for LanguageTool
        self.tool = language_tool_python.LanguageTool('en-US')

    def process(self, text: str) -> str:
        if self.tool is None:
            self.load_model()
            
        # Check and automatically correct grammar
        corrected_text = self.tool.correct(text)
        return corrected_text
