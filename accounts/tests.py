from django.test import TestCase
from django.urls import reverse

from .models import Perfil


class CadastroTest(TestCase):
    def test_cadastro_cliente_cria_perfil_e_redireciona(self):
        response = self.client.post(reverse("cadastro"), {
            "username": "cliente_teste",
            "first_name": "Cliente",
            "email": "cliente@example.com",
            "password1": "TesteForte123!",
            "password2": "TesteForte123!",
            "tipo": Perfil.Tipo.CLIENTE,
        })

        self.assertRedirects(response, reverse("projects:painel_cliente"))
        usuario = response.wsgi_request.user
        usuario.refresh_from_db()
        self.assertEqual(usuario.perfil.tipo, Perfil.Tipo.CLIENTE)

    def test_logout_redireciona_para_pagina_inicial(self):
        from django.contrib.auth.models import User

        usuario = User.objects.create_user("usuario", password="TesteForte123!")
        self.client.login(username="usuario", password="TesteForte123!")

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("projects:index"))
