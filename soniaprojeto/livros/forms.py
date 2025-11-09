# livros/forms.py

from django import forms
from .models import Livro

class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['titulo', 'autor', 'isbn']
        labels = {
            'titulo': 'Título do Livro',
            'autor': 'Nome do Autor',
            'isbn': 'ISBN (13 dígitos)',
        }