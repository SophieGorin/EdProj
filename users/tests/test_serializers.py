from django.test import TestCase
from django.contrib.auth import get_user_model
from rest_framework.exceptions import ValidationError
from users.serializers import UserRegistrationSerializer, UserSerializer
from typing import Dict, Any

User = get_user_model()

class UserSerializerTest(TestCase):
    """Тесты для сериализаторов пользователей"""
    
    def setUp(self) -> None:
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123',
            phone='+71234567890',
            address='Test Address'
        )
    
    def test_user_serializer(self) -> None:
        """Тест сериализатора пользователя"""
        serializer = UserSerializer(instance=self.user)
        data = serializer.data
        
        self.assertEqual(data['id'], self.user.id)
        self.assertEqual(data['username'], self.user.username)
        self.assertEqual(data['email'], self.user.email)
        self.assertEqual(data['phone'], self.user.phone)
        self.assertEqual(data['address'], self.user.address)
        self.assertNotIn('password', data)
    
    def test_user_registration_serializer_valid(self) -> None:
        """Тест валидной регистрации"""
        data = {
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'testpass123',
            'password2': 'testpass123',
            'phone': '+79876543210',
            'address': 'New Address'
        }
        
        serializer = UserRegistrationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        
        user = serializer.save()
        self.assertEqual(user.username, data['username'])
        self.assertEqual(user.email, data['email'])
        self.assertTrue(user.check_password(data['password']))
    
    def test_user_registration_serializer_password_mismatch(self) -> None:
        """Тест несовпадения паролей"""
        data = {
            'username': 'newuser',
            'email': 'new@example.com',
            'password': 'testpass123',
            'password2': 'differentpass',
        }
        
        serializer = UserRegistrationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('password', serializer.errors)
    
    def test_user_registration_serializer_duplicate_email(self) -> None:
        """Тест дублирования email"""
        data = {
            'username': 'another',
            'email': self.user.email,  # Существующий email
            'password': 'testpass123',
            'password2': 'testpass123',
        }
        
        serializer = UserRegistrationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('email', serializer.errors)