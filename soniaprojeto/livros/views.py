from django.shortcuts import render

# livros/views.py

from django.shortcuts import render, redirect
from .forms import LivroForm
from .models import Livro

def cadastrar_livro(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            # Salva o novo livro e obtém o objeto salvo
            livro_salvo = form.save()
            # Redireciona para a página de resultados, passando o ID
            return redirect('resultado_cadastro', livro_id=livro_salvo.pk)
    else:
        # Requisição GET: exibe o formulário vazio
        form = LivroForm()

    return render(request, 'livros/cadastrar_livro.html', {'form': form})


def resultado_cadastro(request, livro_id):
    try:
        # Busca o livro recém-cadastrado pelo ID (primary key)
        livro = Livro.objects.get(pk=livro_id)
    except Livro.DoesNotExist:
        # Caso o ID seja inválido
        return render(request, 'livros/livro_nao_encontrado.html', {})

    # Exibe a página de resultado com os dados do livro
    return render(request, 'livros/resultado_cadastro.html', {'livro': livro})
