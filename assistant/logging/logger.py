import json
from datetime import datetime

class Logger:
    """
    Logs all prompts and completions for dataset building and future fine-tuning.
    """
    def __init__(self, log_file_path):
        self.log_file_path = log_file_path
        self.logs = []

    def log_interaction(self, prompt, completion, metadata=None):
        entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "prompt": prompt,
            "completion": completion,
            "metadata": metadata or {}
        }
        self.logs.append(entry)
        with open(self.log_file_path, "a") as f:
            f.write(json.dumps(entry) + "\n")

    def export_logs(self, export_path):
        with open(export_path, "w") as f:
            json.dump(self.logs, f, indent=2)