from django import forms

from .models import Livro


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ("titulo", "autor", "isbn", "descricao", "ano_publicacao", "preco", "estoque")
        widgets = {"descricao": forms.Textarea(attrs={"rows": 4})}
