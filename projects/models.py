from django.conf import settings
from django.db import models


class Projeto(models.Model):
    titulo = models.CharField("Título", max_length=150)
    descricao = models.TextField("Descrição")
    link = models.URLField("Link do projeto", blank=True)
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="projetos",
    )
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo