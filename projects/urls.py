from django.urls import path

from . import views

app_name = "projects"

urlpatterns = [
    path("", views.index, name="index"),
    path("aluno/painel/", views.painel_aluno, name="painel_aluno"),
    path("aluno/projetos/novo/", views.cadastrar_projeto, name="cadastrar"),
    path("aluno/projetos/<int:pk>/editar/", views.editar_projeto, name="editar"),
    path("aluno/projetos/<int:pk>/excluir/", views.excluir_projeto, name="excluir"),
    path("aluno/projetos/<int:pk>/gastos/novo/", views.cadastrar_gasto, name="cadastrar_gasto"),
    path("aluno/pedidos/<int:pk>/aceitar/", views.aceitar_pedido, name="aceitar_pedido"),
    path("aluno/pedidos/<int:pk>/recusar/", views.recusar_pedido, name="recusar_pedido"),
    path("cliente/painel/", views.painel_cliente, name="painel_cliente"),
    path("cliente/pedidos/novo/", views.criar_pedido, name="criar_pedido"),
    path("diretor/painel/", views.painel_diretor, name="painel_diretor"),
]
