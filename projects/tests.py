from datetime import date
from decimal import Decimal

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from accounts.models import Perfil
from .models import Gasto, Pedido, Projeto


class GastoTest(TestCase):
    def setUp(self):
        self.aluno = User.objects.create_user("aluno", password="TesteForte123!")
        self.aluno.perfil.tipo = Perfil.Tipo.ALUNO
        self.aluno.perfil.save()
        self.projeto = Projeto.objects.create(
            titulo="Projeto teste",
            descricao="Descrição",
            aluno=self.aluno,
        )

    def test_aluno_registra_gasto(self):
        self.client.login(username="aluno", password="TesteForte123!")
        response = self.client.post(
            reverse("projects:cadastrar_gasto", args=[self.projeto.pk]),
            {"descricao": "Material", "valor": "25.50", "data": date.today().isoformat()},
        )

        self.assertRedirects(response, reverse("projects:painel_aluno"))
        gasto = Gasto.objects.get(projeto=self.projeto)
        self.assertEqual(gasto.valor, Decimal("25.50"))


class PedidoTest(TestCase):
    def setUp(self):
        self.aluno = User.objects.create_user("aluno_pedido", password="TesteForte123!")
        self.aluno.perfil.tipo = Perfil.Tipo.ALUNO
        self.aluno.perfil.save()
        self.cliente = User.objects.create_user("cliente_pedido", password="TesteForte123!")
        self.cliente.perfil.tipo = Perfil.Tipo.CLIENTE
        self.cliente.perfil.save()
        self.pedido = Pedido.objects.create(
            titulo="Projeto solicitado",
            descricao="Detalhes do pedido",
            cliente=self.cliente,
        )

    def test_aluno_aceita_pedido_e_cria_projeto(self):
        self.client.login(username="aluno_pedido", password="TesteForte123!")

        response = self.client.post(
            reverse("projects:aceitar_pedido", args=[self.pedido.pk])
        )

        self.assertRedirects(response, reverse("projects:painel_aluno"))
        self.pedido.refresh_from_db()
        self.assertEqual(self.pedido.status, Pedido.Status.APROVADO)
        self.assertEqual(self.pedido.aluno, self.aluno)
        self.assertTrue(Projeto.objects.filter(
            titulo="Projeto solicitado",
            aluno=self.aluno,
        ).exists())
