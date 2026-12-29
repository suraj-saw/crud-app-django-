from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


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
        user = User.objects.get(username='alice', email='alice@example.com')
        self.assertFalse(user.has_usable_password())

    def test_retrieve_list(self):
        User.objects.create(username='bob', email='bob@example.com')
        list_response = self.client.get(reverse('retrieve_list'))
        self.assertContains(list_response, 'bob')
        self.assertContains(list_response, 'bob@example.com')

    def test_update_user(self):
        user = User.objects.create(username='carol', email='carol@example.com')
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
        user = User.objects.create(username='dave', email='dave@example.com')
        list_response = self.client.get(reverse('delete_list'))
        self.assertContains(list_response, 'dave')

        response = self.client.post(reverse('delete_user', args=[user.pk]))
        self.assertRedirects(response, reverse('retrieve_list'))
        self.assertFalse(User.objects.filter(pk=user.pk).exists())
