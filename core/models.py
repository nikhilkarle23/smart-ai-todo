from django.db import models


# Create your models here.
class Task(models.Model):
    TASK_CATEGORY = (
        ("Work", "Work"),
        ("Study", "Study"),
        ("Personal", "Personal"),
    )

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=TASK_CATEGORY)
    priority = models.CharField(max_length=20)
    complexity = models.IntegerField(null=True, blank=True)
    explanation = models.TextField(blank=True)

    estimated_time = models.FloatField(null=True, blank=True)
    actual_time = models.FloatField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
