from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import UserProfile

User = get_user_model()


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['username', 'email']


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']

    def save(self, commit=True):
        is_new = self.instance.pk is None
        user = super().save(commit=False)
        if is_new and not user.password:
            user.set_unusable_password()
        if commit:
            user.save()
        return user
