from django.test import TestCase
from django.urls import reverse

from .models import UserDetail


class UserCRUDTests(TestCase):
    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Create User')

    def test_create_user(self):
        response = self.client.post(reverse('create_user'), {
            'username': 'alice',
            'email': 'alice@example.com',
        })
        self.assertRedirects(response, reverse('retrieve_list'))
        self.assertTrue(UserDetail.objects.filter(username='alice', email='alice@example.com').exists())

    def test_retrieve_list_and_detail(self):
        user = UserDetail.objects.create(username='bob', email='bob@example.com')
        list_response = self.client.get(reverse('retrieve_list'))
        self.assertContains(list_response, 'bob')
        self.assertContains(list_response, 'bob@example.com')

        detail_response = self.client.get(reverse('retrieve_detail', args=[user.pk]))
        self.assertContains(detail_response, 'bob')
        self.assertContains(detail_response, 'bob@example.com')

    def test_update_user(self):
        user = UserDetail.objects.create(username='carol', email='carol@example.com')
        list_response = self.client.get(reverse('update_list'))
        self.assertContains(list_response, 'carol')

        response = self.client.post(reverse('update_user', args=[user.pk]), {
            'username': 'carol_updated',
            'email': 'carol.updated@example.com',
        })
        self.assertRedirects(response, reverse('retrieve_list'))
        user.refresh_from_db()
        self.assertEqual(user.username, 'carol_updated')
        self.assertEqual(user.email, 'carol.updated@example.com')

    def test_delete_user(self):
        user = UserDetail.objects.create(username='dave', email='dave@example.com')
        list_response = self.client.get(reverse('delete_list'))
        self.assertContains(list_response, 'dave')

        response = self.client.post(reverse('delete_user', args=[user.pk]))
        self.assertRedirects(response, reverse('retrieve_list'))
        self.assertFalse(UserDetail.objects.filter(pk=user.pk).exists())
