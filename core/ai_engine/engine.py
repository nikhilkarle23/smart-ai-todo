def analyze_task(text):
    text = text.lower()
    explanation = []

    # Priority
    if any(word in text for word in ["urgent", "asap", "today", "tomorrow"]):
        priority = "High"
        explanation.append("Marked High priority due to urgency keywords.")
    elif any(word in text for word in ["prepare", "submit", "review"]):
        priority = "Medium"
        explanation.append("Marked Medium priority due to task preparation keywords.")
    else:
        priority = "Low"
        explanation.append("Marked Low priority as no urgency detected.")

    # Time
    if any(word in text for word in ["meeting", "call"]):
        estimated_time = "30 minutes"
        explanation.append("Estimated 30 minutes based on meeting/call keyword.")
    elif any(word in text for word in ["prepare", "write", "code"]):
        estimated_time = "1–2 hours"
        explanation.append("Estimated 1–2 hours due to task complexity.")
    elif any(word in text for word in ["learn", "study", "practice"]):
        estimated_time = "2–3 hours"
        explanation.append("Estimated longer time for learning activity.")
    else:
        estimated_time = "30–45 minutes"
        explanation.append("Used default time assumption.")

    # Category
    if any(word in text for word in ["office", "client", "project"]):
        category = "Work"
        explanation.append("Categorized as Work-related task.")
    elif any(word in text for word in ["study", "learn", "exam"]):
        category = "Study"
        explanation.append("Categorized as Study-related task.")
    else:
        category = "Personal"
        explanation.append("Categorized as Personal task.")

    return {
        "priority": priority,
        "estimated_time": estimated_time,
        "category": category,
        "explanation": explanation,
    }
