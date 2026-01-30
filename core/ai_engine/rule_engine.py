def analyze_task(task_text):
    task = task_text.lower()

    if "bug" in task or "fix" in task:
        return {"category": "Work", "priority": "High", "complexity": 4}
    elif "study" in task or "learn" in task:
        return {"category": "Study", "priority": "Medium", "complexity": 3}
    else:
        return {"category": "Personal", "priority": "Low", "complexity": 2}
