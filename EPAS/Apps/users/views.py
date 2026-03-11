from django.shortcuts import render
from .serializers import RegisterSerilizers,CustomTokenObtainPairSerializer
from .models import User
from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView

class Register_View(generics.CreateAPIView):
    permission_classes = [permissions.AllowAny] 
    serializer_class=RegisterSerilizers
    queryset=User.objects.all()


class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer