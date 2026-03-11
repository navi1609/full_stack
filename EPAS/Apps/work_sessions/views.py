from rest_framework import generics
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.utils import timezone
from .models import WorkSession
from .serializers import WorkSessionSerializer

class Start_session(generics.CreateAPIView):

    serializer_class = WorkSessionSerializer
    queryset = WorkSession.objects.all()
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user=self.request.user
        active_session=WorkSession.objects.filter(user=user, end_time__isnull=True).first()
        if active_session:
            raise ValidationError({"message": "You Already Have An Active Session."})
        serializer.save(user=user, start_time=timezone.now())

class End_session(generics.CreateAPIView):

    serializer_class = WorkSessionSerializer
    queryset = WorkSession.objects.all()
    permission_classes = [IsAuthenticated]


    def perform_create(self, serializer):
        user=self.request.user
        active_session=WorkSession.objects.filter(user=user, end_time__isnull=True).first()
        if not active_session:
             raise ValidationError({"message": "No Active Session Found."})
        end_time=timezone.now()
        active_session.end_session(end_time)  
        serializer = self.get_serializer(active_session)
        return Response({
            "message": "Work session ended.",
            "session": serializer.data
        })

class My_sessions(generics.ListAPIView):
    serializer_class = WorkSessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return WorkSession.objects.filter(user=self.request.user)