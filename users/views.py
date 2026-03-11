from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.contrib.auth import get_user_model
from django.http import HttpRequest
import logging

from .serializers import UserSerializer, UserRegistrationSerializer, CustomTokenObtainPairSerializer

User = get_user_model()
logger = logging.getLogger(__name__)

class UserRegistrationView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny]
    
    def create(self, request, *args, **kwargs):
        logger.info(f"Попытка регистрации нового пользователя с email: {request.data.get('email')}")
        response = super().create(request, *args, **kwargs)
        if response.status_code == status.HTTP_201_CREATED:
            logger.info(f"Пользователь успешно зарегистрирован: {request.data.get('email')}")
        else:
            logger.warning(f"Ошибка регистрации пользователя: {response.data}")
        return response

class UserProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user
    
    def update(self, request, *args, **kwargs):
        logger.info(f"Обновление профиля пользователя: {request.user.email}")
        response = super().update(request, *args, **kwargs)
        logger.info(f"Профиль пользователя успешно обновлен: {request.user.email}")
        return response

class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer
    
    def post(self, request, *args, **kwargs):
        logger.info(f"Попытка входа пользователя: {request.data.get('email')}")
        response = super().post(request, *args, **kwargs)
        if response.status_code == status.HTTP_200_OK:
            logger.info(f"Пользователь успешно вошел: {request.data.get('email')}")
        else:
            logger.warning(f"Ошибка входа пользователя: {request.data.get('email')}")
        return response