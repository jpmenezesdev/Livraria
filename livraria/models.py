from django.db import models


class Livro(models.Model):
    titulo = models.CharField("título", max_length=200)
    autor = models.CharField("autor", max_length=160)
    isbn = models.CharField("ISBN", max_length=20, blank=True, null=True, unique=True)
    descricao = models.TextField("descrição", blank=True)
    ano_publicacao = models.SmallIntegerField("ano de publicação", blank=True, null=True)
    preco = models.DecimalField("preço", max_digits=8, decimal_places=2, default=0)
    estoque = models.PositiveIntegerField("estoque", default=0)
    criado_em = models.DateTimeField("cadastrado em", auto_now_add=True)
    atualizado_em = models.DateTimeField("atualizado em", auto_now=True)

    class Meta:
        ordering = ["titulo"]
        verbose_name = "livro"
        verbose_name_plural = "livros"

    def __str__(self):
        return self.titulo
