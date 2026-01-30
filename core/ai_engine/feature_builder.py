CATEGORY_MAP = {
    "Work": 0,
    "Study": 1,
    "Personal": 2,
}

def build_features(ai_output, user_context):
    return {
        "task_type": CATEGORY_MAP[ai_output["category"]],
        "complexity": ai_output["complexity"],
        "past_performance": user_context.get("avg_task_time", 3.0),
        "hours_available": user_context.get("hours_available", 6),
        "distractions": user_context.get("distractions", 3),
    }
