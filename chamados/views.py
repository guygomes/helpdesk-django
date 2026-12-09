from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from .forms import ChamadoForm, ComentarioForm
from .models import Chamado
from django.contrib import messages
from django.core.paginator import Paginator
import csv
from django.http import HttpResponse

@login_required
def lista_chamados(request):
    chamados = Chamado.objects.all()
    busca = request.GET.get('q', '').strip()
    status = request.GET.get('status', '')
    prioridade = request.GET.get('prioridade', '')
    if busca:
        chamados = chamados.filter(titulo__icontains=busca)
    if status:
        chamados = chamados.filter(status=status)
    if prioridade:
        chamados = chamados.filter(prioridade=prioridade)
    
    paginador = Paginator(chamados, 10)
    pagina = paginador.get_page(request.GET.get('pagina'))

    contexto = {
        'chamados': pagina,
        'pagina': pagina,
        'busca': busca,
        'status_selecionado': status,
        'prioridade_selecionada': prioridade,
        'total': Chamado.objects.count(),
        'abertos': Chamado.objects.filter(status='Aberto').count(),
        'em_andamento': Chamado.objects.filter(status='Em Andamento').count(),
        'concluidos': Chamado.objects.filter(status='Concluído').count(),
        'grafico_status': [
    Chamado.objects.filter(status='Aberto').count(),
    Chamado.objects.filter(status='Em Andamento').count(),
    Chamado.objects.filter(status='Concluído').count(),
    Chamado.objects.filter(status='Cancelado').count(),
        ],
        'grafico_prioridade': [
    Chamado.objects.filter(prioridade='Baixa').count(),
    Chamado.objects.filter(prioridade='Média').count(),
    Chamado.objects.filter(prioridade='Alta').count(),
    Chamado.objects.filter(prioridade='Crítica').count(),
        ],
    }
    return render(request, 'chamados/lista.html', contexto)

@login_required
def novo_chamado(request):
    if request.method == 'POST':
        form = ChamadoForm(request.POST, request.FILES, instance=chamado)
        if form.is_valid():
            form.save()
            messages.success(request, "Chamado criado com sucesso.")
            return redirect('lista')
    else:
        form = ChamadoForm()
    return render(request, 'chamados/novo.html', {'form': form})

@login_required
def detalhe_chamado(request, pk):
    chamado = get_object_or_404(Chamado, pk=pk)
    if request.method == 'POST':
        if request.POST.get('acao') == 'comentar':
            form = ComentarioForm(request.POST)
            if form.is_valid():
                comentario = form.save(commit=False)
                comentario.chamado = chamado
                comentario.autor = request.user
                comentario.save()
                messages.success(request, "Status atualizado.")
            return redirect('detalhe', pk=chamado.pk)
        novo_status = request.POST.get('status', '')
        if novo_status:
            chamado.status = novo_status
            chamado.save()
            messages.success(request, "Status atualizado.")
        return redirect('lista')
    form = ComentarioForm()
    return render(request, 'chamados/detalhe.html', {'chamado': chamado, 'form': form})

def cadastro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            messages.success(request, "Conta criada. Bem-vindo à NexaHelp!")
            return redirect('lista')
    else:
        form = UserCreationForm()
    return render(request, 'registration/cadastro.html', {'form': form})

@login_required
def editar_chamado(request, pk):
    chamado = get_object_or_404(Chamado, pk=pk)
    if request.method == 'POST':
        form = ChamadoForm(request.POST, request.FILES, instance=chamado)
        if form.is_valid():
            form.save()
            messages.success(request, "Chamado atualizado.")
            return redirect('detalhe', pk=chamado.pk)
    else:
        form = ChamadoForm(instance=chamado)
    return render(request, 'chamados/editar.html', {'form': form, 'chamado': chamado})


@login_required
def excluir_chamado(request, pk):
    chamado = get_object_or_404(Chamado, pk=pk)
    if request.method == 'POST':
        chamado.delete()
        messages.success(request, "Chamado excluído.")
        return redirect('lista')
    return render(request, 'chamados/excluir.html', {'chamado': chamado})

@login_required
def exportar_csv(request):
    resposta = HttpResponse(content_type="text/csv; charset=utf-8")
    resposta["Content-Disposition"] = 'attachment; filename="chamados.csv"'
    escritor = csv.writer(resposta, delimiter=";")
    escritor.writerow(["#", "Título", "Descrição", "Solicitante", "Responsável", "Prioridade", "Status", "Criado em", "Prazo SLA"])
    for c in Chamado.objects.all():
        escritor.writerow([
            c.pk, c.titulo, c.descricao, c.solicitante, c.responsavel,
            c.prioridade, c.status,
            c.criado_em.strftime("%d/%m/%Y %H:%M"),
            c.prazo.strftime("%d/%m/%Y %H:%M"),
        ])
    return resposta