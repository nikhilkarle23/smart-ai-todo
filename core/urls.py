from django.urls import path, include
from .views import create_task, list_tasks, update_actual_time

urlpatterns = [
    path('tasks/', include([
        path('', list_tasks, name="list_tasks"),
        path('create/', create_task, name="create_task"),
        path("<int:task_id>/actual-time/", update_actual_time),
    ])),
]
