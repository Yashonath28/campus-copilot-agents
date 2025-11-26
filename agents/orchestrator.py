# agents/orchestrator.py

from agents.planner_agent import PlannerAgent
from agents.resource_agent import ResourceAgent
from agents.doubt_agent import DoubtAgent
from agents.progress_agent import ProgressAgent
from tools.studyplan_storage import StudyPlanStorage
from memory.memory_bank import MemoryBank
from agents.parallel_agent import ParallelResourceAgent
from agents.loop_agent import LoopAgent


class Orchestrator:
    """
    Orchestrator:
    Controls the flow between all agents and tools.
    """

    def __init__(self, user_id: str = "default_user"):
        self.user_id = user_id

        # Core components
        self.planner = PlannerAgent()
        self.resource_agent = ResourceAgent()
        self.doubt_agent = DoubtAgent()

        # Tools / Memory
        self.plan_storage = StudyPlanStorage()
        self.memory_bank = MemoryBank()
        self.progress_agent = ProgressAgent(
            user_id=self.user_id,
            memory_bank=self.memory_bank
        )

        # NEW: advanced agents
        self.parallel_agent = ParallelResourceAgent()
        self.loop_agent = LoopAgent(self)

    # --- Study Planning ---

    def create_and_save_plan(self, subjects, days, hours):
        plan = self.planner.create_plan(subjects, days, hours)
        self.plan_storage.save_plan(self.user_id, plan)
        return plan

    def load_existing_plan(self):
        return self.plan_storage.load_plan(self.user_id)

    # --- Resources ---

    def get_resources(self, query: str):
        return self.resource_agent.fetch_resources(query)

    # --- Doubts ---

    def ask_doubt(self, question: str, code: str | None = None):
        return self.doubt_agent.answer(question, code)

    # --- Progress ---

    def update_progress(self, topic: str, status: str):
        return self.progress_agent.update_progress(topic, status)

    def get_progress(self):
        return self.progress_agent.get_progress()

    # --- NEW: Parallel Multi-Source Resources ---

    async def get_parallel_resources(self, query: str) -> dict:
        """
        Uses ParallelResourceAgent to fetch:
        - YouTube
        - curated search
        - articles
        - docs
        in parallel.
        """
        return await self.parallel_agent.fetch_all(query)

    # --- NEW: Daily Loop Monitor Agent ---

    def run_daily_monitor(self) -> dict:
        """
        Run one iteration of the LoopAgent daily check.
        """
        return self.loop_agent.run_daily_check()
