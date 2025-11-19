# agents/intent_agent.py
class IntentAgent:
    def run(self, text: str) -> str:
        question_words = ["who", "what", "when", "where", "why", "how"]
        if text.strip().endswith("?") or any(w in text.lower() for w in question_words):
            return "question"
        return "note"
