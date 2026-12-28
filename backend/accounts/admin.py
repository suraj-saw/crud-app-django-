from django.contrib import admin

from .models import UserDetail


@admin.register(UserDetail)
class UserDetailAdmin(admin.ModelAdmin):
    list_display = ('id', 'username', 'email')
