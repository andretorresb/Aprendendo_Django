from django.http import HttpResponse
from django.shortcuts import render

def teste_view(request):
    return HttpResponse('Essa é a rota de teste')

def index_view(request):
    return render(request, 'index.html')