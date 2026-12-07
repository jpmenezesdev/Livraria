from django.contrib import admin

from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "isbn", "preco", "estoque")
    search_fields = ("titulo", "autor", "isbn")
