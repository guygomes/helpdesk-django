from django.contrib import admin
from .models import Chamado

@admin.register(Chamado)
class ChamadoAdmin(admin.ModelAdmin):
    list_display = ['id', 'titulo', 'solicitante', 'prioridade', 'status', 'criado_em']
    list_filter = ['status', 'prioridade']
    search_fields = ['titulo', 'solicitante']