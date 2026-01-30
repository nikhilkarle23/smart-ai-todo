from core.models import Task
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parent / "workload_model.pkl"

CATEGORY_MAP = {
    "Work": 0,
    "Study": 1,
    "Personal": 2,
}

def train_workload_model():
    tasks = Task.objects.exclude(actual_time__isnull=True)

    if tasks.count() < 50:
        return False

    rows = []

    for task in tasks:
        rows.append({
            "task_type": CATEGORY_MAP[task.category],
            "complexity": task.complexity or 3,
            "past_performance": task.actual_time,
            "hours_available": 8,
            "distractions": 3,
            "actual_time": task.actual_time,
        })

    df = pd.DataFrame(rows)

    X = df[
        [
            "task_type",
            "complexity",
            "past_performance",
            "hours_available",
            "distractions",
        ]
    ]
    y = df["actual_time"]

    model = LinearRegression()
    model.fit(X, y)

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_PATH)

    return True
