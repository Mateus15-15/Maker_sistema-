from django.conf import settings
from django.db import models
from decimal import Decimal


class Projeto(models.Model):
    class Status(models.TextChoices):
        PLANEJAMENTO = "planejamento", "Planejamento"
        EM_ANDAMENTO = "em_andamento", "Em andamento"
        CONCLUIDO = "concluido", "Concluído"
        CANCELADO = "cancelado", "Cancelado"

    titulo = models.CharField("Título", max_length=150)
    descricao = models.TextField("Descrição")
    link = models.URLField("Link do projeto", blank=True)
    video = models.FileField("Vídeo de prévia", upload_to="projetos/videos/", blank=True)
    imagem = models.ImageField("Imagem de prévia", upload_to="projetos/imagens/", blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PLANEJAMENTO)
    prazo = models.DateField("Prazo", null=True, blank=True)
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

    @property
    def gasto_total(self):
        return sum((gasto.valor for gasto in self.gastos.all()), Decimal("0"))


class Pedido(models.Model):
    class Status(models.TextChoices):
        ABERTO = "aberto", "Aberto"
        EM_ANALISE = "em_analise", "Em análise"
        APROVADO = "aprovado", "Aprovado"
        RECUSADO = "recusado", "Recusado"

    titulo = models.CharField("Título", max_length=150)
    descricao = models.TextField("Descrição")
    cliente = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="pedidos",
    )
    aluno = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="pedidos_aceitos",
        null=True,
        blank=True,
    )
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.ABERTO)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-criado_em"]

    def __str__(self):
        return self.titulo


class Gasto(models.Model):
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name="gastos")
    descricao = models.CharField("Descrição", max_length=200)
    valor = models.DecimalField("Valor", max_digits=10, decimal_places=2)
    data = models.DateField("Data")

    class Meta:
        ordering = ["-data", "-pk"]

    def __str__(self):
        return f"{self.descricao} - R$ {self.valor}"