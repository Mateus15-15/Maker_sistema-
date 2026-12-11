from django import forms

from .models import Gasto, Pedido, Projeto


class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "descricao", "link", "imagem", "video", "status", "prazo"]
        widgets = {
            "descricao": forms.Textarea(attrs={"rows": 5}),
            "prazo": forms.DateInput(attrs={"type": "date"}),
        }


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["titulo", "descricao"]
        widgets = {"descricao": forms.Textarea(attrs={"rows": 5})}


class GastoForm(forms.ModelForm):
    class Meta:
        model = Gasto
        fields = ["descricao", "valor", "data"]
        widgets = {"data": forms.DateInput(attrs={"type": "date"})}