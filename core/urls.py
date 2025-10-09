from django.urls import path

from core.views import auth

urlpatterns = [
    path('auth/login', auth.login, name='login'),
]