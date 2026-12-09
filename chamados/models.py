from django.db import models
from django.conf import settings
from datetime import timedelta

class Chamado(models.Model):
    class Prioridade(models.TextChoices):
        BAIXA = 'Baixa', 'Baixa'
        MEDIA = 'Média', 'Média'
        ALTA = 'Alta', 'Alta'
        CRITICA = 'Crítica', 'Crítica'

    class Status(models.TextChoices):
        ABERTO = 'Aberto', 'Aberto'
        EM_ANDAMENTO = 'Em Andamento', 'Em Andamento'
        CONCLUIDO = 'Concluído', 'Concluído'
        CANCELADO = 'Cancelado', 'Cancelado'

    anexo = models.FileField(upload_to="anexos/", blank=True, null=True)
    titulo = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    solicitante = models.CharField(max_length=80)
    responsavel = models.CharField(max_length=80, blank=True)
    prioridade = models.CharField(
        max_length=20,
        choices=Prioridade.choices,
        default=Prioridade.MEDIA,
    )
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.ABERTO,
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f'#{self.pk} - {self.titulo}'

    @property
    def prazo(self):
        horas = {
            "Crítica": 4,
            "Alta": 8,
            "Média": 24,
            "Baixa": 72,
        }
        return self.criado_em + timedelta(hours=horas.get(self.prioridade, 24))

    @property
    def atrasado(self):
        from django.utils import timezone
        return self.status not in ("Concluído", "Cancelado") and timezone.now() > self.prazo

class Comentario(models.Model):
    chamado = models.ForeignKey(
        Chamado,
        on_delete=models.CASCADE,
        related_name="comentarios",
    )
    autor = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["criado_em"]

    def __str__(self):
        return f"Comentário de {self.autor} no chamado #{self.chamado_id}"