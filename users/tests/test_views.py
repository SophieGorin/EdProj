from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from typing import Dict, Any

User = get_user_model()

class UserViewTest(TestCase):
    """Тесты для представлений пользователей"""
    
    def setUp(self) -> None:
        self.client = APIClient()
        self.register_url = reverse('user-register')
        self.token_url = reverse('token-obtain')
        self.profile_url = reverse('user-profile')
        
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'password2': 'testpass123',
            'phone': '+71234567890',
            'address': 'Test Address'
        }
        
        self.user = User.objects.create_user(
            username='existing',
            email='existing@example.com',
            password='pass123'
        )
    
    def test_user_registration_success(self) -> None:
        """Тест успешной регистрации"""
        response = self.client.post(self.register_url, self.user_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['email'], self.user_data['email'])
        self.assertEqual(response.data['username'], self.user_data['username'])
        self.assertNotIn('password', response.data)
        
        # Проверяем, что пользователь создан в БД
        self.assertTrue(User.objects.filter(email=self.user_data['email']).exists())
    
    def test_user_registration_password_mismatch(self) -> None:
        """Тест регистрации с несовпадающими паролями"""
        data = self.user_data.copy()
        data['password2'] = 'different'
        
        response = self.client.post(self.register_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('password', response.data)
    
    def test_user_registration_duplicate_email(self) -> None:
        """Тест регистрации с существующим email"""
        data = self.user_data.copy()
        data['email'] = self.user.email
        
        response = self.client.post(self.register_url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('email', response.data)
    
    def test_token_obtain_success(self) -> None:
        """Тест успешного получения токена"""
        # Сначала создаем пользователя
        self.client.post(self.register_url, self.user_data, format='json')
        
        # Пытаемся получить токен
        response = self.client.post(self.token_url, {
            'email': self.user_data['email'],
            'password': self.user_data['password']
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)
        self.assertIn('user', response.data)
    
    def test_token_obtain_invalid_credentials(self) -> None:
        """Тест получения токена с неверными данными"""
        response = self.client.post(self.token_url, {
            'email': 'nonexistent@example.com',
            'password': 'wrongpass'
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_profile_access_authenticated(self) -> None:
        """Тест доступа к профилю авторизованного пользователя"""
        # Получаем токен
        token_response = self.client.post(self.token_url, {
            'email': self.user.email,
            'password': 'pass123'
        }, format='json')
        
        token = token_response.data['access']
        
        # Запрашиваем профиль с токеном
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        response = self.client.get(self.profile_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], self.user.email)
    
    def test_profile_access_unauthenticated(self) -> None:
        """Тест доступа к профилю неавторизованного пользователя"""
        response = self.client.get(self.profile_url)
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        