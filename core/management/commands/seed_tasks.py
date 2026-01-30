from django.core.management.base import BaseCommand
from core.models import Task
import random

class Command(BaseCommand):
    help = "Seed dummy tasks for ML training"

    def handle(self, *args, **kwargs):
        categories = ["Work", "Study", "Personal"]

        for i in range(200):
            category = random.choice(categories)
            complexity = random.randint(1, 5)

            # realistic logic
            base_time = complexity * random.uniform(0.8, 1.2)

            if category == "Work":
                actual_time = base_time + random.uniform(0.5, 2.0)
            elif category == "Study":
                actual_time = base_time + random.uniform(0.3, 1.5)
            else:
                actual_time = base_time + random.uniform(0.2, 1.0)

            Task.objects.create(
                title=f"Dummy Task {i}",
                description="Auto generated for ML training",
                category=category,
                priority="Medium",
                complexity=complexity,
                estimated_time=None,
                actual_time=round(actual_time, 2),
                explanation="Synthetic training data"
            )

        self.stdout.write(self.style.SUCCESS("✅ Dummy tasks created"))
