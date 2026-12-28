from django.urls import path

from . import views

urlpatterns = [
    path('', views.update_list, name='update_list'),
    path('<int:pk>/', views.update_user, name='update_user'),
]
