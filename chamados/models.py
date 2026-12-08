from django.db import models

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