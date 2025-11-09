# livros/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Rota para o formulário de cadastro
    path('cadastrar/', views.cadastrar_livro, name='cadastrar_livro'),
    
    # Rota para o resultado (usa <int:livro_id> para capturar o ID)
    path('resultado/<int:livro_id>/', views.resultado_cadastro, name='resultado_cadastro'),
]