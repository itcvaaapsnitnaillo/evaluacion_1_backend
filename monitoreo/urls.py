"""
URL configuration for monitoreo project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from dispositivos import views as dispositivos_views


n = 1
if n == 1:
    urlpatterns = [
        path('admin/', admin.site.urls),
        path('accounts/', include('django.contrib.auth.urls')),
        path('dispositivos/api/', dispositivos_views.api_dispositivos, name='api_dispositivos'),  # esta es la del JS
        path('', include('dispositivos.urls')),
    ]


if n == 2:
    from django.contrib.auth import views as auth_views
    urlpatterns = [
        path('admin/', admin.site.urls),
        path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
        path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),

        # Esta línea es la única que necesitas para los dispositivos
        path('', include('dispositivos.urls')),
    ]

if n == 3:
    from django.contrib import admin
    from django.urls import path, include

    urlpatterns = [
        path('admin/', admin.site.urls),
        path('accounts/', include('django.contrib.auth.urls')),
        path('', include('dispositivos.urls')),
    ]