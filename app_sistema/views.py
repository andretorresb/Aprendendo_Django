from django.shortcuts import render,redirect, get_object_or_404
from .forms import TarefaForm
from .models import TarefaModel
from django.http import HttpRequest

# Create your views here.


def app_home(request):
    contexto = {
        'nome': 'Andre',
        'tarefas':TarefaModel.objects.all()
    }
    return render(request, 'tarefas/home.html', contexto)

def app_adicionar(request:HttpRequest):
    if request.method == "POST":
        formulario = TarefaForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect('pag_botao:home')


    contexto = {
        'form':TarefaForm
    }
    return render(request, 'tarefas/adicionar.html', contexto)

def app_remover(request:HttpRequest, id):
    tarefa = get_object_or_404(TarefaModel, id=id)
    tarefa.delete()
    return redirect('pag_botao:home')

def app_editar(request:HttpRequest, id):
    tarefa = get_object_or_404(TarefaModel, id=id)
    if request.method == "POST":
        formulario = TarefaForm(request.POST, instance=tarefa)
        if formulario.is_valid():
            formulario.save()
            return redirect('pag_botao:home')
        
    formulario = TarefaForm(instance=tarefa)
    context = {
        'form':formulario
    }
    return render(request, 'tarefas/editar.html', context)