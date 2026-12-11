from django.conf import settings
from django.db import models


class Perfil(models.Model):
    class Tipo(models.TextChoices):
        ALUNO = "aluno", "Aluno"
        CLIENTE = "cliente", "Cliente"
        DIRETOR = "diretor", "Diretor"

    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="perfil",
    )
    tipo = models.CharField(max_length=10, choices=Tipo.choices, default=Tipo.ALUNO)

    def __str__(self):
        return f"{self.usuario.get_full_name() or self.usuario.username} - {self.get_tipo_display()}"