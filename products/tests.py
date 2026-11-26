from decimal import Decimal

from django.test import TestCase
from rest_framework.test import APIClient

from .models import Product


class ProductListAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.product = Product.objects.create(
            name='Тестовый товар',
            price=Decimal('199.99'),
            description='Описание товара',
        )

    def test_returns_products_as_json(self):
        response = self.client.get('/api/products/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        self.assertEqual(
            response.json(),
            [
                {
                    'id': self.product.id,
                    'name': 'Тестовый товар',
                    'price': '199.99',
                    'description': 'Описание товара',
                }
            ],
        )

    def test_post_creates_product_in_database(self):
        response = self.client.post(
            '/api/products/',
            {
                'name': 'Новый товар',
                'price': '349.50',
                'description': 'Добавлен через API',
            },
            format='json',
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Product.objects.count(), 2)
        created_product = Product.objects.get(id=response.json()['id'])
        self.assertEqual(created_product.name, 'Новый товар')
        self.assertEqual(created_product.price, Decimal('349.50'))
        self.assertEqual(created_product.description, 'Добавлен через API')

        list_response = self.client.get('/api/products/')
        self.assertEqual(list_response.status_code, 200)
        self.assertEqual(len(list_response.json()), 2)


class ProductAdminTest(TestCase):
    def test_product_is_registered_in_admin(self):
        from django.contrib import admin

        self.assertIn(Product, admin.site._registry)
