"""
URL configuration for IMS_backend project.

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
from django.http import HttpResponse
from django.contrib import admin
from django.urls import path, include


def home(request):
        return HttpResponse(
                """
                <html>
                    <head><title>IOT Management System</title></head>
                    <body style="font-family: Arial, sans-serif; padding: 32px;">
                        <h1>IOT Management System</h1>
                        <p>Backend is running.</p>
                        <ul>
                            <li><a href="/admin/">Admin</a></li>
                            <li><a href="/api/auth/register/">Register API</a></li>
                            <li><a href="/api/auth/login/">Login API</a></li>
                        </ul>
                    </body>
                </html>
                """,
                content_type="text/html",
        )

urlpatterns = [
        path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('api/auth/', include('authentication.urls')),
]