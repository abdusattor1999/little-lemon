"""
Unit tests for Little Lemon restaurant API.

Run with:
    python manage.py test restaurant
"""

import json
from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status

from .models import Menu, Booking


class MenuListGetTest(TestCase):
    """Test GET /api/menu/ — public access."""

    def setUp(self):
        Menu.objects.create(name='Bruschetta', price='7.99', description='Toasted bread', inventory=50)
        Menu.objects.create(name='Greek Salad', price='12.99', description='Fresh salad', inventory=30)

    def test_menu_list_returns_200(self):
        """Anonymous users can list menu items."""
        client = APIClient()
        response = client.get('/api/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_menu_list_returns_all_items(self):
        """Menu list returns all created items."""
        client = APIClient()
        response = client.get('/api/menu/')
        data = response.json()
        self.assertEqual(len(data), 2)

    def test_menu_item_fields_present(self):
        """Each menu item contains expected fields."""
        client = APIClient()
        response = client.get('/api/menu/')
        item = response.json()[0]
        for field in ('id', 'name', 'price', 'description', 'inventory'):
            self.assertIn(field, item)


class MenuCreateTest(TestCase):
    """Test POST /api/menu/ — requires authentication."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.menu_payload = {
            'name': 'Lemon Dessert',
            'price': '5.50',
            'description': 'Our signature dessert',
            'inventory': 20,
        }

    def test_create_menu_unauthenticated_returns_401(self):
        """Unauthenticated POST to /api/menu/ is rejected."""
        response = self.client.post('/api/menu/', self.menu_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_menu_authenticated_returns_201(self):
        """Authenticated POST creates a menu item."""
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/menu/', self.menu_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.json()['name'], 'Lemon Dessert')

    def test_create_menu_persisted_in_db(self):
        """Created menu item is saved to the database."""
        self.client.force_authenticate(user=self.user)
        self.client.post('/api/menu/', self.menu_payload, format='json')
        self.assertTrue(Menu.objects.filter(name='Lemon Dessert').exists())


class MenuDetailTest(TestCase):
    """Test GET/PUT/DELETE /api/menu/{id}/."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.menu_item = Menu.objects.create(
            name='Pasta', price='14.99', description='Italian pasta', inventory=15
        )

    def test_get_menu_detail_returns_200(self):
        """Anonymous user can retrieve a single menu item."""
        response = self.client.get(f'/api/menu/{self.menu_item.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['name'], 'Pasta')

    def test_update_menu_authenticated(self):
        """Authenticated PUT updates the menu item."""
        self.client.force_authenticate(user=self.user)
        payload = {'name': 'Pasta Updated', 'price': '15.99', 'description': 'Updated', 'inventory': 10}
        response = self.client.put(f'/api/menu/{self.menu_item.pk}/', payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.json()['name'], 'Pasta Updated')

    def test_delete_menu_authenticated(self):
        """Authenticated DELETE removes the menu item."""
        self.client.force_authenticate(user=self.user)
        response = self.client.delete(f'/api/menu/{self.menu_item.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Menu.objects.filter(pk=self.menu_item.pk).exists())

    def test_get_nonexistent_menu_returns_404(self):
        """GET on non-existent menu item returns 404."""
        response = self.client.get('/api/menu/99999/')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)


class BookingListTest(TestCase):
    """Test GET /api/booking/ — requires authentication."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='bookuser', password='bookpass123')
        Booking.objects.create(name='Alice', no_of_guests=2, booking_date='2025-12-01T19:00:00Z')
        Booking.objects.create(name='Bob', no_of_guests=4, booking_date='2025-12-02T20:00:00Z')

    def test_booking_list_unauthenticated_returns_401(self):
        """Anonymous GET /api/booking/ is rejected."""
        response = self.client.get('/api/booking/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_booking_list_authenticated_returns_200(self):
        """Authenticated user can list bookings."""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/booking/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_booking_list_returns_all_items(self):
        """Booking list returns all created bookings."""
        self.client.force_authenticate(user=self.user)
        response = self.client.get('/api/booking/')
        self.assertEqual(len(response.json()), 2)


class BookingCreateTest(TestCase):
    """Test POST /api/booking/ — requires authentication."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='bookuser2', password='bookpass123')
        self.booking_payload = {
            'name': 'Charlie',
            'no_of_guests': 3,
            'booking_date': '2025-12-05T18:30:00Z',
        }

    def test_create_booking_unauthenticated_returns_401(self):
        """Unauthenticated POST /api/booking/ is rejected."""
        response = self.client.post('/api/booking/', self.booking_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_create_booking_authenticated_returns_201(self):
        """Authenticated user can create a booking."""
        self.client.force_authenticate(user=self.user)
        response = self.client.post('/api/booking/', self.booking_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.json()['name'], 'Charlie')

    def test_create_booking_persisted_in_db(self):
        """Created booking is saved to the database."""
        self.client.force_authenticate(user=self.user)
        self.client.post('/api/booking/', self.booking_payload, format='json')
        self.assertTrue(Booking.objects.filter(name='Charlie').exists())


class UserRegistrationTest(TestCase):
    """Test POST /auth/users/ — user registration via Djoser."""

    def setUp(self):
        self.client = APIClient()
        self.registration_payload = {
            'username': 'newuser',
            'password': 'StrongPass123!',
            'email': 'newuser@example.com',
        }

    def test_user_registration_returns_201(self):
        """New user can register via /auth/users/."""
        response = self.client.post('/auth/users/', self.registration_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_registered_user_exists_in_db(self):
        """Registered user is persisted in the database."""
        self.client.post('/auth/users/', self.registration_payload, format='json')
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_duplicate_registration_returns_400(self):
        """Registering with an existing username returns 400."""
        self.client.post('/auth/users/', self.registration_payload, format='json')
        response = self.client.post('/auth/users/', self.registration_payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)


class JWTAuthTest(TestCase):
    """Test JWT login via /auth/jwt/create/."""

    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='jwtuser', password='jwtpass123')

    def test_login_returns_access_and_refresh_tokens(self):
        """Valid credentials return access and refresh JWT tokens."""
        response = self.client.post(
            '/auth/jwt/create/',
            {'username': 'jwtuser', 'password': 'jwtpass123'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.json()
        self.assertIn('access', data)
        self.assertIn('refresh', data)

    def test_login_invalid_credentials_returns_401(self):
        """Invalid credentials return 401."""
        response = self.client.post(
            '/auth/jwt/create/',
            {'username': 'jwtuser', 'password': 'wrongpassword'},
            format='json',
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_access_booking_with_jwt_token(self):
        """Booking list is accessible using a valid JWT Bearer token."""
        token_response = self.client.post(
            '/auth/jwt/create/',
            {'username': 'jwtuser', 'password': 'jwtpass123'},
            format='json',
        )
        access_token = token_response.json()['access']
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access_token}')
        response = self.client.get('/api/booking/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
