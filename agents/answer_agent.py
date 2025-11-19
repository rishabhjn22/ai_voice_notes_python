# agents/answer_agent.py
import subprocess, json

class AnswerAgent:
    def run(self, question: str) -> str:
        # Use Ollama CLI call for local LLaMA model
        cmd = ["ollama", "run", "phi3", question]
        result = subprocess.run(cmd, capture_output=True, text=True)
        return result.stdout.strip()
