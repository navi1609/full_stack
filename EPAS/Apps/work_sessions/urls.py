from django.urls import path
from .views import Start_session,End_session,My_sessions
urlpatterns=[
    path('start/', Start_session.as_view()),
    path('end/', End_session.as_view()),
    path('my-sessions/', My_sessions.as_view()),
]
