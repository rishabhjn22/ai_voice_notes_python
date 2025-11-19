# agents/summarizer_agent.py
from transformers import pipeline

class SummarizerAgent:
    def __init__(self):
        self.summarizer = pipeline("summarization", model="facebook/bart-large-cnn")

    def run(self, text: str) -> str:
        summary = self.summarizer(text, max_length=80, min_length=20, do_sample=False)
        return summary[0]["summary_text"]
