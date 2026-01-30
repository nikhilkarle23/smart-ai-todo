from django.core.management.base import BaseCommand
from core.models import Task
import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path

MODEL_PATH = Path("core/ml/workload_model.pkl")

class Command(BaseCommand):
    help = "Train workload prediction model from Task table"

    def handle(self, *args, **kwargs):
        tasks = Task.objects.exclude(actual_time__isnull=True)

        if tasks.count() < 20:
            self.stdout.write(self.style.ERROR("❌ Not enough data to train model"))
            return

        rows = []

        for task in tasks:
            rows.append({
                "task_type": 0 if task.category == "Work" else 1 if task.category == "Study" else 2,
                "complexity": task.complexity or 3,

                # derived / default values
                "past_performance": task.actual_time,
                "hours_available": 8,
                "distractions": 3,

                "actual_time": task.actual_time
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

        self.stdout.write(self.style.SUCCESS("✅ Workload model trained with full feature set"))
