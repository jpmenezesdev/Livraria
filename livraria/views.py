from django.contrib import messages
from django.contrib.auth.decorators import permission_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LivroForm
from .models import Livro


def cadastro(request):
    return render(request, "livraria/cadastro_restrito.html")


def lista_livros(request):
    livros = Livro.objects.all()
    busca = request.GET.get("q", "").strip()
    if busca:
        livros = livros.filter(titulo__icontains=busca) | livros.filter(autor__icontains=busca)
    return render(request, "livraria/lista_livros.html", {"livros": livros, "busca": busca})


@permission_required("livraria.add_livro", raise_exception=True)
def criar_livro(request):
    form = LivroForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Livro cadastrado com sucesso.")
        return redirect("livraria:lista")
    return render(request, "livraria/form_livro.html", {"form": form, "titulo_pagina": "Cadastrar livro"})


@permission_required("livraria.change_livro", raise_exception=True)
def atualizar_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    form = LivroForm(request.POST or None, instance=livro)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Livro atualizado com sucesso.")
        return redirect("livraria:lista")
    return render(request, "livraria/form_livro.html", {"form": form, "titulo_pagina": "Editar livro"})


@permission_required("livraria.delete_livro", raise_exception=True)
def remover_livro(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == "POST":
        livro.delete()
        messages.success(request, "Livro removido do catálogo.")
        return redirect("livraria:lista")
    return render(request, "livraria/remover_livro.html", {"livro": livro})
