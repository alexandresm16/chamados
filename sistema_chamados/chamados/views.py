from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Chamado
from .forms import ChamadoForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('meus_chamados')  # redireciona após login bem-sucedido
        else:
            messages.error(request, 'Usuário ou senha inválidos.')

    return render(request, 'chamados/login.html')

@login_required
def criar_chamado(request):
    if request.method == 'POST':
        form = ChamadoForm(request.POST)
        if form.is_valid():
            chamado = form.save(commit=False)
            chamado.usuario = request.user  # associa o chamado ao usuário logado
            chamado.save()
            return redirect('meus_chamados')  # ou redirecione para onde quiser
    else:
        form = ChamadoForm()

    return render(request, 'novo_chamado.html', {'form': form})



@login_required
def meus_chamados(request):
    chamados = Chamado.objects.filter(usuario=request.user)
    return render(request, 'meus_chamados.html', {'chamados': chamados})

@login_required
def detalhe_chamado(request, chamado_id):
    chamado = get_object_or_404(Chamado, id=chamado_id, usuario=request.user)
    return render(request, 'detalhe_chamado.html', {'chamado': chamado})
