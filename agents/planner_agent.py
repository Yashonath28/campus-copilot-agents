class PlannerAgent:
    """
    Planner Agent:
    Creates a day-wise or week-wise study plan based on
    subjects, topics, exam dates and daily available hours.
    """

    def create_plan(self, subjects, days, hours_per_day):
        plan = []
        total_topics = sum(len(v) for v in subjects.values())
        topics_per_day = max(1, total_topics // days)

        current_day = 1
        daily_bucket = []

        for subject, topic_list in subjects.items():
            for topic in topic_list:
                daily_bucket.append(f"{subject}: {topic}")

                if len(daily_bucket) == topics_per_day:
                    plan.append({
                        "day": current_day,
                        "topics": daily_bucket
                    })
                    current_day += 1
                    daily_bucket = []

        # remaining topics
        if daily_bucket:
            plan.append({
                "day": current_day,
                "topics": daily_bucket
            })

        return {
            "hours_per_day": hours_per_day,
            "study_plan": plan
        }
