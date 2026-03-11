from django.test import TestCase
from django.contrib.auth import get_user_model
from cart.models import Cart
from typing import Any

User = get_user_model()

class UserModelTest(TestCase):
    """Тесты для модели пользователя"""
    
    def setUp(self) -> None:
        """Подготовка данных перед каждым тестом"""
        self.user_data = {
            'username': 'testuser',
            'email': 'test@example.com',
            'password': 'testpass123',
            'phone': '+71234567890',
            'address': 'Test Address'
        }
    
    def test_create_user(self) -> None:
        """Тест создания обычного пользователя"""
        user = User.objects.create_user(**self.user_data)
        
        self.assertEqual(user.username, self.user_data['username'])
        self.assertEqual(user.email, self.user_data['email'])
        self.assertEqual(user.phone, self.user_data['phone'])
        self.assertEqual(user.address, self.user_data['address'])
        self.assertTrue(user.check_password(self.user_data['password']))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
    
    def test_create_superuser(self) -> None:
        """Тест создания суперпользователя"""
        admin_user = User.objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='admin123'
        )
        
        self.assertTrue(admin_user.is_staff)
        self.assertTrue(admin_user.is_superuser)
    
    def test_user_str_method(self) -> None:
        """Тест строкового представления пользователя"""
        user = User.objects.create_user(**self.user_data)
        self.assertEqual(str(user), self.user_data['email'])
    
    def test_user_auto_cart_creation(self) -> None:
        """Тест автоматического создания корзины при регистрации"""
        user = User.objects.create_user(**self.user_data)
        
        # Проверяем, что корзина создалась автоматически
        self.assertTrue(hasattr(user, 'cart'))
        self.assertIsInstance(user.cart, Cart)
        self.assertEqual(user.cart.user, user)

    def test_user_email_unique(self) -> None:
        """Тест уникальности email"""
        User.objects.create_user(**self.user_data)
        
        with self.assertRaises(Exception):
            User.objects.create_user(
                username='another',
                email=self.user_data['email'],  # Тот же email
                password='pass123'
            )