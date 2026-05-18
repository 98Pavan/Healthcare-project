from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Pages App → ROOT (Home, About, Services, etc.)
    path('', include('pages.urls')),

    # Appointments App
    path('appointments/', include('wellness.urls')),

    # Accounts App
    path('accounts/', include('accounts.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
]
