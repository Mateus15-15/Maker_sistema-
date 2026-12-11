from django.contrib.auth import views as auth_views
from django.urls import path

from . import views
from .forms import LoginForm

urlpatterns = [
    path("login/", views.login_personalizado, name="login"),
    path("logout/", views.logout_usuario, name="logout"),
    path("cadastro/", views.cadastro, name="cadastro"),
]