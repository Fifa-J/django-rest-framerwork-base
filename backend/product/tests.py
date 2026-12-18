from django.contrib.auth import get_user_model
from django.contrib.auth.models import Permission
from django.test import TestCase
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient

from .models import Product


class ProductEndpointTests(TestCase):
    def test_product_endpoint_includes_discount(self):
        Product.objects.create(name='Test product', content='Test content', price='10.00')

        response = APIClient().get('/product/create-show/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()[0]['my_discount'], '5.00')

    def test_product_list_is_public(self):
        product = Product.objects.create(
            name='Test product',
            content='Test content',
            price='10.00',
        )

        response = APIClient().get('/product/list/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()[0]['url'],
            f'http://testserver/product/{product.pk}/',
        )

    def test_product_creation_requires_authentication(self):
        response = APIClient().post(
            '/product/create/',
            {'name': 'Test', 'content': 'Test content', 'price': '10.00'},
        )

        self.assertEqual(response.status_code, 401)

    def test_staff_with_add_permission_can_create_with_token(self):
        user = get_user_model().objects.create_user(
            username='product-editor',
            password='test-password',
            is_staff=True,
        )
        permission = Permission.objects.get(
            content_type__app_label='product',
            codename='add_product',
        )
        user.user_permissions.add(permission)
        token = Token.objects.create(user=user)
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        response = client.post(
            '/product/create/',
            {'name': 'Test', 'content': 'Test content', 'price': '10.00'},
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(Product.objects.count(), 1)

    def test_non_staff_user_cannot_create_even_with_model_permission(self):
        user = get_user_model().objects.create_user(
            username='regular-user',
            password='test-password',
        )
        permission = Permission.objects.get(
            content_type__app_label='product',
            codename='add_product',
        )
        user.user_permissions.add(permission)
        client = APIClient()
        client.force_authenticate(user=user)

        response = client.post(
            '/product/create/',
            {'name': 'Test', 'content': 'Test content', 'price': '10.00'},
        )

        self.assertEqual(response.status_code, 403)

    def test_update_and_delete_require_their_model_permissions(self):
        product = Product.objects.create(
            name='Test',
            content='Test content',
            price='10.00',
        )
        user = get_user_model().objects.create_user(
            username='product-admin',
            password='test-password',
            is_staff=True,
        )
        user.user_permissions.add(
            Permission.objects.get(content_type__app_label='product', codename='add_product')
        )
        token = Token.objects.create(user=user)
        client = APIClient()
        client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

        update_url = f'/product/{product.pk}/update/'
        delete_url = f'/product/{product.pk}/delete/'
        product_data = {'name': 'Updated', 'content': 'Updated content', 'price': '12.00'}

        self.assertEqual(client.put(update_url, product_data).status_code, 403)
        self.assertEqual(client.delete(delete_url).status_code, 403)

        user.user_permissions.add(
            Permission.objects.get(content_type__app_label='product', codename='change_product'),
            Permission.objects.get(content_type__app_label='product', codename='delete_product'),
        )

        self.assertEqual(client.put(update_url, product_data).status_code, 200)
        self.assertEqual(client.delete(delete_url).status_code, 204)
