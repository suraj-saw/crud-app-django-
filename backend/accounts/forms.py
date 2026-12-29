from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

User = get_user_model()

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


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']
