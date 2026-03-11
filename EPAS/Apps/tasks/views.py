from .models import Task
from rest_framework import generics,views
from rest_framework.permissions import IsAuthenticated
from .serializers import TaskSerializer,TaskCreateSerializer
from Apps.analytics.permissions import IsAdminRole
from django.utils import timezone
from rest_framework import response,status


class My_Task(generics.ListAPIView):
    serializer_class=TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Task.objects.filter(assigned_to=self.request.user)

class Mark_task_complete(generics.UpdateAPIView):
    queryset=Task.objects.all()
    serializer_class=TaskSerializer
    permission_classes=[IsAuthenticated]

    def get_object(self):
        pk = self.kwargs.get("pk")
        return Task.objects.get(id=pk, assigned_to=self.request.user)

    def perform_update(self, serializer):
        task = self.get_object()
        if task.status == 'completed':
            raise Exception("Task already completed")
        task.mark_completed()


class AdminAssignTaskView(views.APIView):
    permission_classes = [IsAdminRole]

    def post(self, request):
        serializer = TaskCreateSerializer(data=request.data)

        if serializer.is_valid():
            task = serializer.save(
                assigned_by=request.user,
                status='pending',
                assigned_at=timezone.now()
            )

            return response.Response(
                {"message": "Task assigned successfully"},
                status=status.HTTP_201_CREATED
            )

        return response.Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)