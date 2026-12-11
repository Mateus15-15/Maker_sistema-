from django.contrib import admin
from .models import Gasto, Pedido, Projeto


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "aluno", "status", "prazo", "criado_em")
    list_filter = ("status",)
    search_fields = ("titulo", "descricao", "aluno__username")


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "cliente", "status", "criado_em")
    list_filter = ("status",)


@admin.register(Gasto)
class GastoAdmin(admin.ModelAdmin):
    list_display = ("descricao", "projeto", "valor", "data")
