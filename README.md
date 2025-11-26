Campus Copilot – Multi-Agent Study & Placement Mentor

Agents for Good — Google x Kaggle AI Agents Intensive Capstone Project (2025)

🔍 Overview

Campus Copilot is a multi-agent AI system designed to help college students manage their study load, prepare for exams, and stay consistent during placements.
It acts like a personal academic assistant that can plan schedules, fetch learning resources, solve doubts, and track progress.

Built for the Agents for Good track, the project focuses on improving education quality and reducing student stress by automating repetitive academic tasks.

🎯 Problem

Modern college students face several issues:

Heavy syllabus + tight exam timelines

Difficulty organizing daily study plans

Too many online resources → confusion

No personalized progress tracking

Struggle understanding complex topics

No single system that manages planning + resources + doubt solving

Traditional apps (To-Do lists, YouTube playlists, Notion) help only partially.
They cannot think, adapt, or coordinate tasks like an AI agent.

💡 Solution — Campus Copilot

Campus Copilot uses a multi-agent architecture inspired by the Google ADK (Agent Development Kit).
The system intelligently coordinates different agents to support a student’s entire learning workflow.

✔️ What it can do:

Create personalized study plans

Suggest curated learning resources

Answer subject doubts

Track progress & weak areas

Provide daily/weekly reports

🤖 Agents Overview
1️⃣ Planner Agent

Creates a detailed timetable using:

Subjects

Topics

Exam dates

Hours/day

It distributes topics logically across available days.

2️⃣ Resource Agent

Fetches or recommends:

Best YouTube playlists

Articles

Practice sheets

Tutorials

(Currently uses curated resources; can be upgraded to web search tools.)

3️⃣ Doubt Solver Agent

Explains:

Coding questions

Theory concepts

Technical interview questions

Gemini/LLM can be integrated here.

4️⃣ Progress Tracker Agent

Maintains:

Completed topics

Weak areas

Pending tasks

Helps students stay accountable and consistent.

5️⃣ Orchestrator Agent

The brain of the system.
Decides which agent should handle the user request and coordinates the workflow.

🏗 System Architecture
User Input
      ↓
Orchestrator Agent
      ↓
 ┌─────────────┬──────────────┬───────────────┬────────────────┐
 │ Planner     │ Resource      │ Doubt Solver  │ Progress       │
 │ Agent       │ Agent         │ Agent         │ Tracker Agent  │
 └─────────────┴──────────────┴───────────────┴────────────────┘
      ↓
Final Combined Output

📁 Project Structure
campus-copilot-agents/
│
├── agents/
│   ├── planner_agent.py
│   ├── resource_agent.py
│   ├── doubt_agent.py
│   ├── progress_agent.py
│   └── orchestrator.py
│
├── tools/
│   ├── search_tool.py
│   ├── code_exec_tool.py
│   └── studyplan_storage.py
│
├── memory/
│   └── memory_bank.py
│
├── tests/
│   └── agent_tests.py
│
├── main.py
├── requirements.txt
└── README.md

▶️ How to Run Locally
1. Install requirements
pip install -r requirements.txt

2. Run the main program
python main.py

🔬 Example Output

Study plan for 5 days

DSA curated resources

Doubt explanation (e.g., Linked List)

Progress update (completed/pending)

📈 Impact

Campus Copilot helps students:

Save 5–8 hours/week

Reduce stress

Stay consistent

Improve discipline

Strengthen knowledge for exams & placements

This makes it a high-value education tool under the Agents for Good track.

🚀 Future Enhancements

Integration with Google Calendar

Analyse YouTube/website data live

Add Gemini Flash for advanced doubt solving

Create a mobile UI

Support for Telugu + English mix questions

Analytics dashboard for progress

🏁 Conclusion

Campus Copilot demonstrates how multi-agent systems can meaningfully improve students’ productivity and learning quality.
It’s simple, effective, and aligns strongly with the competition theme.