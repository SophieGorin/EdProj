from django.test import TestCase
from django.contrib.auth import get_user_model
from products.models import Category, Product
from decimal import Decimal
from typing import Any

User = get_user_model()

class CategoryModelTest(TestCase):
    """Тесты для модели категории"""
    
    def setUp(self) -> None:
        self.category = Category.objects.create(
            name='Электроника',
            slug='elektronika',
            description='Тестовая категория'
        )
    
    def test_create_category(self) -> None:
        """Тест создания категории"""
        self.assertEqual(self.category.name, 'Электроника')
        self.assertEqual(self.category.slug, 'elektronika')
        self.assertEqual(self.category.description, 'Тестовая категория')
    
    def test_category_str_method(self) -> None:
        """Тест строкового представления категории"""
        self.assertEqual(str(self.category), 'Электроника')
    
    def test_category_slug_unique(self) -> None:
        """Тест уникальности slug"""
        with self.assertRaises(Exception):
            Category.objects.create(
                name='Другая',
                slug='elektronika'  # Тот же slug
            )

class ProductModelTest(TestCase):
    """Тесты для модели товара"""
    
    def setUp(self) -> None:
        self.user = User.objects.create_user(
            username='seller',
            email='seller@example.com',
            password='pass123'
        )
        
        self.category = Category.objects.create(
            name='Электроника',
            slug='elektronika'
        )
        
        self.product = Product.objects.create(
            seller=self.user,
            category=self.category,
            name='Тестовый товар',
            slug='test-product',
            description='Описание тестового товара',
            price=Decimal('1999.99'),
            stock=10,
            available=True
        )
    
    def test_create_product(self) -> None:
        """Тест создания товара"""
        self.assertEqual(self.product.name, 'Тестовый товар')
        self.assertEqual(self.product.slug, 'test-product')
        self.assertEqual(self.product.price, Decimal('1999.99'))
        self.assertEqual(self.product.stock, 10)
        self.assertTrue(self.product.available)
        self.assertEqual(self.product.seller, self.user)
        self.assertEqual(self.product.category, self.category)
    
    def test_product_str_method(self) -> None:
        """Тест строкового представления товара"""
        self.assertEqual(str(self.product), 'Тестовый товар')
    
    def test_product_ordering(self) -> None:
        """Тест сортировки товаров (новые первыми)"""
        product2 = Product.objects.create(
            seller=self.user,
            category=self.category,
            name='Второй товар',
            slug='second-product',
            description='Описание',
            price=Decimal('999.99'),
            stock=5,
            available=True
        )
        
        products = Product.objects.all()
        self.assertEqual(products[0], product2)  # Новый товар первый
        self.assertEqual(products[1], self.product)
    
    def test_product_available_filter(self) -> None:
        """Тест фильтра доступных товаров"""
        Product.objects.create(
            seller=self.user,
            category=self.category,
            name='Недоступный товар',
            slug='unavailable',
            description='Описание',
            price=Decimal('500.00'),
            stock=0,
            available=False
        )
        
        available_products = Product.objects.filter(available=True)
        self.assertEqual(available_products.count(), 1)
        self.assertEqual(available_products.first(), self.product)