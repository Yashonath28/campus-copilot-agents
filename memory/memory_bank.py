# memory/memory_bank.py

"""
Memory Bank

Simple long-term memory implemented over a JSON file.
Stores user profile, preferences, progress, etc.

Used by: ProgressAgent, Orchestrator, tests.
"""

import json
from pathlib import Path


class MemoryBank:
    def __init__(self, file_path: str = "memory_bank.json"):
        self.file = Path(file_path)
        if not self.file.exists():
            self.file.write_text("{}", encoding="utf-8")

    def _load_all(self) -> dict:
        try:
            raw = self.file.read_text(encoding="utf-8")
            return json.loads(raw or "{}")
        except Exception:
            return {}

    def _save_all(self, data: dict) -> None:
        self.file.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def get_user_memory(self, user_id: str) -> dict:
        data = self._load_all()
        return data.get(user_id, {"completed": [], "weak_topics": []})

    def update_user_memory(self, user_id: str, completed=None, weak=None) -> dict:
        data = self._load_all()
        user_mem = data.get(user_id, {"completed": [], "weak_topics": []})

        if completed:
            user_mem["completed"] = list(set(user_mem["completed"] + list(completed)))
        if weak:
            user_mem["weak_topics"] = list(set(user_mem["weak_topics"] + list(weak)))

        data[user_id] = user_mem
        self._save_all(data)
        return user_mem
