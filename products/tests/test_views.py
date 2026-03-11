from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from products.models import Category, Product
from decimal import Decimal
from typing import Dict, Any

User = get_user_model()

class ProductViewTest(TestCase):
    """Тесты для представлений товаров"""
    
    def setUp(self) -> None:
        self.client = APIClient()
        
        # Создаем пользователя-продавца
        self.seller = User.objects.create_user(
            username='seller',
            email='seller@example.com',
            password='seller123'
        )
        
        # Создаем другого пользователя
        self.other_user = User.objects.create_user(
            username='other',
            email='other@example.com',
            password='other123'
        )
        
        # Создаем категорию
        self.category = Category.objects.create(
            name='Электроника',
            slug='elektronika'
        )
        
        # Создаем товар
        self.product = Product.objects.create(
            seller=self.seller,
            category=self.category,
            name='Тестовый товар',
            slug='test-product',
            description='Описание',
            price=Decimal('1999.99'),
            stock=10,
            available=True
        )
        
        # URL'ы
        self.product_list_url = reverse('product-list')
        self.product_detail_url = reverse('product-detail', args=[self.product.id])
        self.product_create_url = reverse('product-create')
        self.category_list_url = reverse('category-list')
    
    def test_product_list(self) -> None:
        """Тест получения списка товаров"""
        response = self.client.get(self.product_list_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
        self.assertEqual(response.data['results'][0]['name'], self.product.name)
    
    def test_product_detail(self) -> None:
        """Тест получения деталей товара"""
        response = self.client.get(self.product_detail_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], self.product.name)
        self.assertEqual(response.data['price'], str(self.product.price))
        self.assertEqual(response.data['seller_name'], self.seller.email)
        self.assertEqual(response.data['category_name'], self.category.name)
    
    def test_product_create_authenticated(self) -> None:
        """Тест создания товара авторизованным пользователем"""
        # Получаем токен
        token_response = self.client.post(reverse('token-obtain'), {
            'email': self.seller.email,
            'password': 'seller123'
        }, format='json')
        
        token = token_response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Создаем товар
        new_product_data = {
            'category': self.category.id,
            'name': 'Новый товар',
            'slug': 'new-product',
            'description': 'Описание нового товара',
            'price': '2999.99',
            'stock': 5
        }
        
        response = self.client.post(self.product_create_url, new_product_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['name'], new_product_data['name'])
        self.assertEqual(response.data['seller'], self.seller.id)
        
        # Проверяем, что товар создан в БД
        self.assertTrue(Product.objects.filter(slug='new-product').exists())
    
    def test_product_create_unauthenticated(self) -> None:
        """Тест создания товара неавторизованным пользователем"""
        new_product_data = {
            'category': self.category.id,
            'name': 'Новый товар',
            'slug': 'new-product',
            'description': 'Описание',
            'price': '2999.99',
            'stock': 5
        }
        
        response = self.client.post(self.product_create_url, new_product_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_product_update_by_owner(self) -> None:
        """Тест обновления товара владельцем"""
        # Получаем токен продавца
        token_response = self.client.post(reverse('token-obtain'), {
            'email': self.seller.email,
            'password': 'seller123'
        }, format='json')
        
        token = token_response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Обновляем товар
        update_url = reverse('product-update', args=[self.product.id])
        updated_data = {
            'category': self.category.id,
            'name': 'Обновленный товар',
            'slug': 'updated-product',
            'description': 'Новое описание',
            'price': '3999.99',
            'stock': 15
        }
        
        response = self.client.put(update_url, updated_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Проверяем обновление в БД
        self.product.refresh_from_db()
        self.assertEqual(self.product.name, 'Обновленный товар')
        self.assertEqual(self.product.price, Decimal('3999.99'))
        self.assertEqual(self.product.stock, 15)
    
    def test_product_update_by_non_owner(self) -> None:
        """Тест обновления товара не владельцем"""
        # Получаем токен другого пользователя
        token_response = self.client.post(reverse('token-obtain'), {
            'email': self.other_user.email,
            'password': 'other123'
        }, format='json')
        
        token = token_response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Пытаемся обновить товар
        update_url = reverse('product-update', args=[self.product.id])
        updated_data = {
            'name': 'Попытка взлома'
        }
        
        response = self.client.put(update_url, updated_data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
    
    def test_product_delete_by_owner(self) -> None:
        """Тест удаления товара владельцем"""
        # Получаем токен продавца
        token_response = self.client.post(reverse('token-obtain'), {
            'email': self.seller.email,
            'password': 'seller123'
        }, format='json')
        
        token = token_response.data['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        # Удаляем товар
        delete_url = reverse('product-delete', args=[self.product.id])
        response = self.client.delete(delete_url)
        
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Проверяем, что товар удален
        self.assertFalse(Product.objects.filter(id=self.product.id).exists())
    
    def test_category_list(self) -> None:
        """Тест получения списка категорий"""
        response = self.client.get(self.category_list_url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['name'], self.category.name)
    
    def test_product_search(self) -> None:
        """Тест поиска товаров"""
        response = self.client.get(self.product_list_url, {'search': 'Тестовый'})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)
    
    def test_product_filter_by_category(self) -> None:
        """Тест фильтрации по категории"""
        response = self.client.get(self.product_list_url, {'category': self.category.id})
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['results']), 1)