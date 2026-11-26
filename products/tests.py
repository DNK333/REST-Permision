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


class ProductAdminTest(TestCase):
    def test_product_is_registered_in_admin(self):
        from django.contrib import admin

        self.assertIn(Product, admin.site._registry)
