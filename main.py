import logging
from agents.orchestrator import Orchestrator

logging.basicConfig(
    level=logging.INFO,
    format="[%(levelname)s] %(message)s"
)


def main():
    logging.info("Starting Campus Copilot demo...")

    user_id = "student_01"
    agent = Orchestrator(user_id=user_id)

    subjects = {
        "DSA": ["Arrays", "Linked Lists", "Stacks", "Queues"],
        "Python": ["Basics", "Functions", "OOP"]
    }

    # --- Study Plan ---
    logging.info("Creating and saving study plan...")
    plan = agent.create_and_save_plan(subjects, days=5, hours=3)
    print("\n=== STUDY PLAN ===")
    print(plan)

    # --- Load Existing Plan ---
    existing_plan = agent.load_existing_plan()
    print("\n=== LOADED PLAN FROM STORAGE ===")
    print(existing_plan)

    # --- Resources ---
    logging.info("Fetching resources for 'dsa basics'...")
    resources = agent.get_resources("dsa basics")
    print("\n=== RESOURCES FOR DSA BASICS ===")
    for r in resources:
        print("-", r)

    # --- Doubt Solving ---
    logging.info("Answering doubt...")
    doubt_response = agent.ask_doubt(
        "Explain Arrays in simple terms.",
        code="""
arr = [1, 2, 3, 4]
print("Array contents:", arr)
"""
    )
    print("\n=== DOUBT RESPONSE ===")
    print("Explanation:\n", doubt_response["explanation"])
    print("Code Output:\n", doubt_response["code_output"])

    # --- Progress Update ---
    logging.info("Updating progress...")
    progress = agent.update_progress("Arrays", "done")
    print("\n=== UPDATED PROGRESS ===")
    print(progress)

    # --- Get Progress Again ---
    print("\n=== CURRENT PROGRESS FROM MEMORY BANK ===")
    print(agent.get_progress())

    logging.info("Demo finished.")


if __name__ == "__main__":
    main()
