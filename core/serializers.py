from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = "__all__"


class TaskActualTimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["actual_time"]

    def validate_actual_time(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                "actual_time must be a positive number"
            )
        return value
