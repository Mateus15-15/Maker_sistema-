from django.urls import path

from . import views

app_name = "projects"

urlpatterns = [
    path("", views.index, name="index"),
    path("aluno/painel/", views.painel_aluno, name="painel_aluno"),
    path("aluno/projetos/novo/", views.cadastrar_projeto, name="cadastrar"),
    path("aluno/projetos/<int:pk>/editar/", views.editar_projeto, name="editar"),
    path("aluno/projetos/<int:pk>/excluir/", views.excluir_projeto, name="excluir"),
]
