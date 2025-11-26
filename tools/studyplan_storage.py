"""
Study Plan Storage Tool

Stores and retrieves study plans in a JSON file.
This acts like a simple long-term storage tool.

Used by: PlannerAgent / Orchestrator
"""

import json
from pathlib import Path

DATA_FILE = Path("study_plans.json")


class StudyPlanStorage:
    def __init__(self):
        if not DATA_FILE.exists():
            DATA_FILE.write_text("{}", encoding="utf-8")

    def _load_all(self) -> dict:
        try:
            raw = DATA_FILE.read_text(encoding="utf-8")
            return json.loads(raw or "{}")
        except Exception:
            return {}

    def _save_all(self, data: dict) -> None:
        DATA_FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def save_plan(self, user_id: str, plan: dict) -> None:
        data = self._load_all()
        data[user_id] = plan
        self._save_all(data)

    def load_plan(self, user_id: str) -> dict | None:
        data = self._load_all()
        return data.get(user_id)
