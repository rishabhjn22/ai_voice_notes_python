# agents/transcriber_agent.py
import whisper

class TranscriberAgent:
    def __init__(self):
        self.model = whisper.load_model("tiny")

    def run(self, audio_path: str) -> str:
        result = self.model.transcribe(audio_path)
        return result["text"]
