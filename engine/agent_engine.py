# engine/agent_engine.py
from agents.transcriber_agent import TranscriberAgent
from agents.intent_agent import IntentAgent
from agents.answer_agent import AnswerAgent
from agents.summarizer_agent import SummarizerAgent

class AgentEngine:
    def __init__(self):
        self.transcriber = TranscriberAgent()
        self.intent = IntentAgent()
        self.answer = AnswerAgent()
        self.summarizer = SummarizerAgent()

    def process_audio(self, audio_path: str):
        text = self.transcriber.run(audio_path)
        intent = self.intent.run(text)

        if intent == "question":
            response = self.answer.run(text)
            return {"type": "answer", "input": text, "response": response}
        else:
            summary = self.summarizer.run(text)
            return {"type": "note", "input": text, "summary": summary}
