from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Perfil


class CadastroForm(UserCreationForm):
    tipo = forms.ChoiceField(label="Tipo de conta", choices=Perfil.Tipo.choices)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "first_name", "email")


class LoginForm(AuthenticationForm):
    pass