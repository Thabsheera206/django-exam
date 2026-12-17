from rest_framework import generics, permissions
from django.contrib.auth.models import User
from .models import ServiceRequest
from .serializers import ServiceRequestSerializer, RegisterSerializer

# Create your views here.

class ServiceRequestListCreate(generics.ListCreateAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer

class ServiceRequestDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = ServiceRequest.objects.all()
    serializer_class = ServiceRequestSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]