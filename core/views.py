from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Task
from .serializers import TaskSerializer, TaskActualTimeSerializer

from .ai_engine.rule_engine import analyze_task
from .ai_engine.feature_builder import build_features
from .ml.predictor import predict_workload
from core.ml.constants import AUTO_RETRAIN_THRESHOLD
from core.ml.trainer import train_workload_model


# Create your views here.
@api_view(["POST"])
def create_task(request):
    title = request.data.get("title", "")
    description = request.data.get("description", "")
    context = request.data.get("context", {})

    if not title:
        return Response(
            {"error": "Title is required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    ai_result = analyze_task(f"{title} {description}")

    features = build_features(
        ai_output=ai_result,
        user_context=context
    )

    predicted_time = predict_workload(features)

    estimated_time = predicted_time
    if estimated_time is None:
        estimated_time = ai_result.get("estimated_time")

    # absolute safety net
    if estimated_time is None:
        estimated_time = features["complexity"] * 1.5

    task = Task.objects.create(
        title=title,
        description=description,
        priority=ai_result["priority"],
        category=ai_result["category"],
        complexity=ai_result["complexity"],
        estimated_time=estimated_time,
        explanation=ai_result.get("explanation", "")
    )

    serializer = TaskSerializer(task)
    return Response(serializer.data, status=status.HTTP_201_CREATED)


@api_view(["GET"])
def list_tasks(request):
    tasks = Task.objects.all().order_by("-created_at")[:50]
    serializer = TaskSerializer(tasks, many=True)
    return Response(serializer.data)


@api_view(["PATCH"])
def update_actual_time(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    serializer = TaskActualTimeSerializer(
        instance=task,
        data=request.data,
        partial=True
    )

    if not serializer.is_valid():
        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    serializer.save()

    completed_tasks = Task.objects.exclude(actual_time__isnull=True).count()

    retrained = False
    if completed_tasks % AUTO_RETRAIN_THRESHOLD == 0:
        retrained = train_workload_model()

    return Response(
        {
            "task_id": task.id,
            "actual_time": serializer.data["actual_time"],
            "completed_tasks": completed_tasks,
            "model_retrained": retrained,
        },
        status=status.HTTP_200_OK
    )
