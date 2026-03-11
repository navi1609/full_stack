from django.urls import path
from .views import Productivity,AdminDashboardView,EmployeePerformanceView,LeaderBoard

urlpatterns = [
    path('my-productivity/', Productivity.as_view()),
    path('admin-dashbaord/', AdminDashboardView.as_view()),
    path('employee/<int:user_id>/', EmployeePerformanceView.as_view()),
    path('admin/leaderboard/', LeaderBoard.as_view()),
]