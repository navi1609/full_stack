from django.urls import path
from .views import My_Task,Mark_task_complete,AdminAssignTaskView

urlpatterns = [
    path('my-tasks/', My_Task.as_view()),
    path('complete-task/<int:pk>/', Mark_task_complete.as_view()),
    path("admin/assign-task/", AdminAssignTaskView.as_view(), name="assign-task"),
]