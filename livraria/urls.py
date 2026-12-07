from django.urls import path

from . import views

app_name = "livraria"

urlpatterns = [
    path("", views.lista_livros, name="lista"),
    path("cadastro/", views.cadastro, name="cadastro"),
    path("livros/novo/", views.criar_livro, name="criar"),
    path("livros/<int:pk>/editar/", views.atualizar_livro, name="editar"),
    path("livros/<int:pk>/remover/", views.remover_livro, name="remover"),
]
