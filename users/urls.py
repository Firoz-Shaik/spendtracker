from django.urls import path
from .views import register, auth

urlpatterns = [
    path('register/', register.RegisterView.as_view(), name='register'),
    path('login/', auth.LoginView.as_view(), name='login'),
]
