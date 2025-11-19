import json
from datetime import datetime

class MemoryAgent:
    def __init__(self, file_path="ai_voice_notes_log.json"):
        self.file_path = file_path

    def get_last_note(self):
        try:
            with open(self.file_path, "r") as f:
                lines = f.readlines()
                if not lines:
                    return "No previous notes found."
                last_note = json.loads(lines[-1])
                return f"Last note: {last_note['summary']}"
        except Exception as e:
            return f"Error reading notes: {e}"
