# agents/loop_agent.py

"""
LoopAgent

Daily monitoring agent that:
- Reads the saved study plan
- Looks at completed + weak topics from MemoryBank
- Suggests next focus areas
- Logs everything into loop_logs.json
"""

import json
from pathlib import Path
from datetime import datetime


class LoopAgent:
    def __init__(self, orchestrator):
        self.orchestrator = orchestrator
        self.log_file = Path("loop_logs.json")
        if not self.log_file.exists():
            self.log_file.write_text("[]", encoding="utf-8")

    def run_daily_check(self) -> dict:
        """
        Perform one "daily" monitoring run.
        Returns the log entry that was appended.
        """
        plan = self.orchestrator.load_existing_plan()
        progress = self.orchestrator.get_progress()

        completed = set(progress.get("completed", []))
        weak = set(progress.get("weak_topics", []))

        # simple "prediction": if weak topics exist, focus there
        if weak:
            next_focus = list(weak)[:3]
        elif completed:
            next_focus = ["Revise: " + list(completed)[0]]
        else:
            next_focus = ["Start with easiest topic from today's plan"]

        entry = {
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "today_plan": plan.get("study_plan", []) if plan else [],
            "completed_topics": list(completed),
            "weak_topics": list(weak),
            "recommended_next_focus": next_focus,
        }

        try:
            old = json.loads(self.log_file.read_text(encoding="utf-8") or "[]")
        except Exception:
            old = []

        old.append(entry)
        self.log_file.write_text(json.dumps(old, indent=2), encoding="utf-8")

        return entry
