from rest_framework import views
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from django.db.models import Sum, Avg, F , ExpressionWrapper, DurationField
from Apps.work_sessions.models import WorkSession
from Apps.tasks.models import Task
from Apps.users.models import User
from .permissions import IsAdminRole
from django.shortcuts import get_object_or_404

class Productivity(views.APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        today = timezone.now().date()

        total_tasks_assigned = Task.objects.filter(assigned_to=user).count()
        
        completed_tasks_qs = Task.objects.filter(assigned_to=user,status='completed')
        
        task_completed=completed_tasks_qs.count()

        if total_tasks_assigned > 0:
            completion_rate = task_completed / total_tasks_assigned
        else:
            completion_rate = 0

        overdue_task=Task.objects.filter(assigned_to=user, status='pending', deadline__lt=today).count()
        
        avg_completion_time = completed_tasks_qs.annotate(
            completion_time=ExpressionWrapper(
                F('completed_at') - F('assigned_at'),
                output_field=DurationField()
            )
        ).aggregate(avg=Avg('completion_time'))['avg']

        productivity_score = max((task_completed * 10) - (overdue_task * 5))
        
        return Response({
            "total_tasks_assigned": total_tasks_assigned,
            "task_completed": task_completed,
            "completion_rate": completion_rate,
            "overdue_task": overdue_task,
            "avg_completion_time": str(avg_completion_time) if avg_completion_time else "0:00:00",
            "productivity_score": productivity_score
        })

class AdminDashboardView(views.APIView):
    permission_classes = [IsAdminRole]

    def get(self, request):
        now = timezone.now()

        total_employees = User.objects.filter(role='employee').count()
        total_tasks = Task.objects.count()
        completed_tasks = Task.objects.filter(status='completed').count()
        pending_tasks = Task.objects.filter(status='pending').count()

        overdue_tasks = Task.objects.filter(
            status='pending',
            deadline__lt=now
        ).count()

        active_sessions = WorkSession.objects.filter(
            end_time__isnull=True
        ).count()

        return Response({
            "total_employees": total_employees,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "pending_tasks": pending_tasks,
            "overdue_tasks": overdue_tasks,
            "active_sessions": active_sessions
        })    
    

class EmployeePerformanceView(views.APIView):
    permission_classes = [IsAdminRole]

    def get(slef,request,user_id):
        employee=get_object_or_404(User,id=user_id, role='employee')

        assigned_tasks = Task.objects.filter(assigned_to=employee)
        
        completed_tasks = assigned_tasks.filter(status='completed')
        
        pending_tasks = assigned_tasks.filter(status='pending')

        overdue_tasks = pending_tasks.filter(
            deadline__lt=timezone.now()
        )

        total_duration = WorkSession.objects.filter(
            user=employee,
            end_time__isnull=False
        ).aggregate(total=Sum('total_duration'))['total']

        total_hours = 0
        if total_duration:
            total_hours = total_duration.total_seconds() / 3600

        completion_rate = 0
        if assigned_tasks.count() > 0:
            completion_rate = (
                completed_tasks.count() / assigned_tasks.count()
            ) * 100

        productivity_score = (
            (completion_rate * 0.6)
            + (min(total_hours, 40) / 40 * 40)
        )

        return Response({
            "employee": employee.username,
            "assigned_tasks": assigned_tasks.count(),
            "completed_tasks": completed_tasks.count(),
            "pending_tasks": pending_tasks.count(),
            "overdue_tasks": overdue_tasks.count(),
            "completion_rate": round(completion_rate, 2),
            "total_hours_worked": round(total_hours, 2),
            "productivity_score": round(productivity_score, 2)
        })

class LeaderBoard(views.APIView):
    permission_classes=[IsAdminRole]
   
    employees=User.objects.filter(role='employee')
    def get(self,request):
        leaderboard=[]
        for employee in self.employees:
            assigned_tasks=Task.objects.filter(assigned_to=employee)
            completed_tasks=Task.objects.filter(status='completed')
            completion_rate = 0
            if assigned_tasks.count() > 0:
                completion_rate = (
                    completed_tasks.count() / assigned_tasks.count()
                ) * 100

            total_duration = WorkSession.objects.filter(
                user=employee,
                end_time__isnull=False
            ).aggregate(total=Sum('total_duration'))['total']

            total_hours = 0
            if total_duration:
                total_hours = total_duration.total_seconds() / 3600

            productivity_score = (
                (completion_rate * 0.6)
                + (min(total_hours, 40) / 40 * 40)
            )

            leaderboard.append({
                "employee": employee.username,
                "completion_rate": round(completion_rate, 2),
                "total_hours": round(total_hours, 2),
                "productivity_score": round(productivity_score, 2)
            })
            leaderboard = sorted(
            leaderboard,
            key=lambda x: x['productivity_score'],
            reverse=True
        )

        return Response(leaderboard)