from django.urls import path

from . import views

urlpatterns = [
    path('', views.user_list, name='retrieve_list'),
    path('<int:pk>/', views.user_detail, name='retrieve_detail'),
]
