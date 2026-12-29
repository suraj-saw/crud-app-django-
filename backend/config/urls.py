from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
    path('create/', include('create.urls')),
    path('users/', include('retrieve.urls')),
    path('update/', include('update.urls')),
    path('delete/', include('delete.urls')),
    path('accounts/', include('accounts.urls')),
    # Standard DRF + SimpleJWT API endpoints
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]
