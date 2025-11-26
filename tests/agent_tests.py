"""
Basic smoke tests for the Campus Copilot agents.
These are not exhaustive, but demonstrate correct wiring and behavior.
"""

import unittest

from agents.planner_agent import PlannerAgent
from agents.resource_agent import ResourceAgent
from agents.doubt_agent import DoubtAgent
from agents.progress_agent import ProgressAgent
from agents.orchestrator import Orchestrator

from memory.memory_bank import MemoryBank


class TestPlannerAgent(unittest.TestCase):
    def test_create_plan_basic(self):
        planner = PlannerAgent()
        subjects = {
            "DSA": ["Arrays", "Linked Lists"],
            "Python": ["Basics"],
        }

        plan = planner.create_plan(subjects, days=3, hours_per_day=2)

        self.assertIn("study_plan", plan)
        self.assertEqual(plan["hours_per_day"], 2)
        self.assertGreaterEqual(len(plan["study_plan"]), 1)


class TestResourceAgent(unittest.TestCase):
    def test_fetch_resources_non_empty(self):
        resource_agent = ResourceAgent()
        res = resource_agent.fetch_resources("dsa basics")
        self.assertIsInstance(res, list)
        self.assertGreater(len(res), 0)


class TestDoubtAgent(unittest.TestCase):
    def test_answer_without_code(self):
        doubt_agent = DoubtAgent()
        resp = doubt_agent.answer("What is an array?")
        self.assertTrue(resp["success"])
        self.assertIn("array", resp["explanation"].lower())

    def test_answer_with_code(self):
        doubt_agent = DoubtAgent()
        resp = doubt_agent.answer(
            "Print an array",
            code="arr = [1,2,3]\nprint(arr)",
        )
        self.assertTrue(resp["success"])
        self.assertIn("[1, 2, 3]", resp["code_output"])


class TestProgressAgent(unittest.TestCase):
    def test_progress_updates(self):
        mem = MemoryBank(file_path="test_memory_bank.json")
        agent = ProgressAgent("test_user", mem)

        prog1 = agent.update_progress("Arrays", "done")
        self.assertIn("Arrays", prog1["completed"])

        prog2 = agent.update_progress("DP", "weak")
        self.assertIn("DP", prog2["weak_topics"])

        # clean up test file manually if needed


class TestOrchestrator(unittest.TestCase):
    def test_full_flow(self):
        orch = Orchestrator(user_id="test_orch_user")

        subjects = {"DSA": ["Arrays"], "Python": ["Basics"]}
        plan = orch.create_and_save_plan(subjects, days=2, hours_per_day=3)
        self.assertIn("study_plan", plan)

        loaded = orch.load_existing_plan()
        self.assertIsNotNone(loaded)

        resources = orch.get_resources("dsa basics")
        self.assertIsInstance(resources, list)

        doubt = orch.ask_doubt("What is a list?", code="lst = [1,2]\nprint(lst)")
        self.assertTrue(doubt["success"])

        prog = orch.update_progress("Arrays", "done")
        self.assertIn("Arrays", prog["completed"])


if __name__ == "__main__":
    unittest.main()
