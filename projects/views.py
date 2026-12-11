from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import Perfil
from .forms import GastoForm, PedidoForm, ProjetoForm
from .models import Gasto, Pedido, Projeto


def tem_tipo(usuario, tipo):
    perfil, _ = Perfil.objects.get_or_create(usuario=usuario)
    return perfil.tipo == tipo


def index(request):
    projetos = Projeto.objects.select_related("aluno")
    busca = request.GET.get("q", "").strip()
    if busca:
        projetos = projetos.filter(titulo__icontains=busca)
    return render(request, "index.html", {"projetos": projetos, "busca": busca})


@login_required
def painel_aluno(request):
    if not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    projetos = Projeto.objects.filter(aluno=request.user)
    pedidos = Pedido.objects.filter(status=Pedido.Status.ABERTO).select_related("cliente")
    pedidos_aceitos = Pedido.objects.filter(aluno=request.user).exclude(status=Pedido.Status.RECUSADO)
    return render(request, "aluno/apainel.html", {
        "projetos": projetos,
        "pedidos": pedidos,
        "pedidos_aceitos": pedidos_aceitos,
    })


@login_required
def aceitar_pedido(request, pk):
    if request.method != "POST" or not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    pedido = get_object_or_404(Pedido, pk=pk, status=Pedido.Status.ABERTO)
    pedido.status = Pedido.Status.APROVADO
    pedido.aluno = request.user
    pedido.save(update_fields=["status", "aluno"])
    Projeto.objects.get_or_create(
        titulo=pedido.titulo,
        descricao=pedido.descricao,
        aluno=request.user,
        defaults={"status": Projeto.Status.PLANEJAMENTO},
    )
    messages.success(request, "Pedido aceito e convertido em projeto.")
    return redirect("projects:painel_aluno")


@login_required
def recusar_pedido(request, pk):
    if request.method != "POST" or not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    pedido = get_object_or_404(Pedido, pk=pk, status=Pedido.Status.ABERTO)
    pedido.status = Pedido.Status.RECUSADO
    pedido.save(update_fields=["status"])
    messages.success(request, "Pedido recusado.")
    return redirect("projects:painel_aluno")


@login_required
def cadastrar_projeto(request):
    if not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    form = ProjetoForm(request.POST or None, request.FILES or None)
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
    if not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    # o filtro por aluno impede editar o projeto de outra pessoa
    projeto = get_object_or_404(Projeto, pk=pk, aluno=request.user)
    form = ProjetoForm(request.POST or None, request.FILES or None, instance=projeto)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Projeto atualizado.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/projeto_form.html",
                  {"form": form, "titulo_pagina": "Editar projeto"})


@login_required
def excluir_projeto(request, pk):
    if not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    projeto = get_object_or_404(Projeto, pk=pk, aluno=request.user)
    if request.method == "POST":
        projeto.delete()
        messages.success(request, "Projeto excluído.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/confirmar_exclusao.html", {"projeto": projeto})


@login_required
def cadastrar_gasto(request, pk):
    if not tem_tipo(request.user, Perfil.Tipo.ALUNO):
        return redirect("projects:index")
    projeto = get_object_or_404(Projeto, pk=pk, aluno=request.user)
    form = GastoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        gasto = form.save(commit=False)
        gasto.projeto = projeto
        gasto.save()
        messages.success(request, "Gasto registrado.")
        return redirect("projects:painel_aluno")
    return render(request, "aluno/gasto_form.html", {"form": form, "projeto": projeto})


@login_required
def painel_cliente(request):
    if not tem_tipo(request.user, Perfil.Tipo.CLIENTE):
        return redirect("projects:index")
    pedidos = Pedido.objects.filter(cliente=request.user)
    return render(request, "cliente/cpainel.html", {"pedidos": pedidos})


@login_required
def criar_pedido(request):
    if not tem_tipo(request.user, Perfil.Tipo.CLIENTE):
        return redirect("projects:index")
    form = PedidoForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        pedido = form.save(commit=False)
        pedido.cliente = request.user
        pedido.save()
        messages.success(request, "Pedido enviado.")
        return redirect("projects:painel_cliente")
    return render(request, "cliente/pedido_form.html", {"form": form})


@login_required
def painel_diretor(request):
    if not tem_tipo(request.user, Perfil.Tipo.DIRETOR):
        return redirect("projects:index")
    projetos = Projeto.objects.select_related("aluno").annotate(
        total_gastos=Sum("gastos__valor"),
        quantidade_gastos=Count("gastos"),
    ).order_by("-criado_em")
    pedidos = Pedido.objects.select_related("cliente").order_by("-criado_em")
    total = sum((projeto.total_gastos or Decimal("0") for projeto in projetos), Decimal("0"))
    return render(
        request,
        "diretor/dpainel.html",
        {"projetos": projetos, "pedidos": pedidos, "total_gastos": total},
    )