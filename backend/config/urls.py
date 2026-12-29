from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('home.urls')),
    path('create/', include('create.urls')),
    path('users/', include('retrieve.urls')),
    path('update/', include('update.urls')),
    path('delete/', include('delete.urls')),
    path('accounts/', include('accounts.urls'))
]
