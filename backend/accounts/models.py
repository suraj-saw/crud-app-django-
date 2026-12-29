from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)

    def __str__(self):
        return f"{self.username} ({self.email})"


class UserProfile(models.Model):
    username = models.CharField(max_length=150, default='')
    email = models.EmailField()

    def __str__(self):
        return f"{self.username} ({self.email})"
