from django.contrib.auth import authenticate, login, logout
from django.shortcuts import redirect, render
from django.contrib import messages

from .forms import CadastroForm
from .models import Perfil


def logout_usuario(request):
    logout(request)
    return redirect("projects:index")


def painel_usuario(usuario):
    perfil, _ = Perfil.objects.get_or_create(usuario=usuario)
    if perfil.tipo == Perfil.Tipo.DIRETOR:
        return "projects:painel_diretor"
    if perfil.tipo == Perfil.Tipo.CLIENTE:
        return "projects:painel_cliente"
    return "projects:painel_aluno"


def login_personalizado(request):
    from .forms import LoginForm

    form = LoginForm(request, request.POST or None)
    if request.method == "POST" and form.is_valid():
        login(request, form.get_user())
        return redirect(painel_usuario(request.user))
    return render(request, "accounts/login.html", {"form": form, "next": request.GET.get("next", "")})


def cadastro(request):
    form = CadastroForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        usuario = form.save()
        Perfil.objects.update_or_create(
            usuario=usuario,
            defaults={"tipo": form.cleaned_data["tipo"]},
        )
        login(request, usuario)
        messages.success(request, "Cadastro realizado com sucesso.")
        return redirect(painel_usuario(usuario))
    return render(request, "accounts/cadastro.html", {"form": form})