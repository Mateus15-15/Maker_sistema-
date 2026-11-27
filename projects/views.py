from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ProjetoForm
from .models import Projeto


def index(request):
    projetos = Projeto.objects.select_related("aluno")
    busca = request.GET.get("q", "").strip()
    if busca:
        projetos = projetos.filter(titulo__icontains=busca)
    return render(request, "index.html", {"projetos": projetos, "busca": busca})


@login_required
def painel_aluno(request):
    projetos = Projeto.objects.filter(aluno=request.user)
    return render(request, "aluno/apainel.html", {"projetos": projetos})


@login_required
def cadastrar_projeto(request):
    form = ProjetoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        projeto = form.save(commit=False)
        projeto.aluno = request.user
        projeto.save()
        messages.success(request, "Projeto cadastrado.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/projeto_form.html",
                  {"form": form, "titulo_pagina": "Novo projeto"})


@login_required
def editar_projeto(request, pk):
    # o filtro por aluno impede editar o projeto de outra pessoa
    projeto = get_object_or_404(Projeto, pk=pk, aluno=request.user)
    form = ProjetoForm(request.POST or None, instance=projeto)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Projeto atualizado.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/projeto_form.html",
                  {"form": form, "titulo_pagina": "Editar projeto"})


@login_required
def excluir_projeto(request, pk):
    projeto = get_object_or_404(Projeto, pk=pk, aluno=request.user)
    if request.method == "POST":
        projeto.delete()
        messages.success(request, "Projeto excluído.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/confirmar_exclusao.html", {"projeto": projeto})