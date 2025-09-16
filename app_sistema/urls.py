from django.urls import path
from .  import views

app_name = "pag_botao"

urlpatterns = [
    path('', views.app_home, name='home'),
    path('adicionar/', views.app_adicionar, name='adicionar'),
    path('remover/<int:id>', views.app_remover, name='remover'),
    path('editar/<int:id>', views.app_editar, name='editar')

]
