from django.urls import path

from . import views

urlpatterns = [
    path('', views.delete_list, name='delete_list'),
    path('<int:pk>/', views.delete_user, name='delete_user'),
]
