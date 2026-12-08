from django.shortcuts import get_object_or_404, redirect, render
from .forms import ChamadoForm
from .models import Chamado

def lista_chamados(request):
    chamados = Chamado.objects.all()
    busca = request.GET.get('q','').strip()
    if busca:
        chamados = chamados.filter(titulo__icontains=busca)
    return render(request, 'chamados/lista.html', {'chamados': chamados, 'busca': busca})

def novo_chamado(request):
    if request.method == 'POST':
        form = ChamadoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista')
    else:
        form = ChamadoForm()
    return render(request, 'chamados/novo.html', {'form': form})

def detalhe_chamado(request, pk):
    chamado = get_object_or_404(Chamado, pk=pk)
    if request.method == 'POST':
        novo_status = request.POST.get('status', '')
        if novo_status:
            chamado.status = novo_status
            chamado.save()
        return redirect('lista')
    return render(request, 'chamados/detalhe.html', {'chamado': chamado})
