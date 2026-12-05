from django.db import models
from django.db.models.functions import Lower


class Artista(models.Model):
    nome = models.CharField(max_length=200)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("nome"),
                name="artista_nome_unico",
                violation_error_message="Já existe um artista com esse nome.",
            )
        ]
        ordering = [Lower("nome")]

    def __str__(self) -> str:
        return self.nome


class Album(models.Model):
    titulo = models.CharField(max_length=200)
    artista = models.ForeignKey(Artista, on_delete=models.PROTECT, related_name="albuns")
    ano_lancamento = models.PositiveSmallIntegerField(null=True, blank=True)
    genero = models.CharField(max_length=100, blank=True)
    nota = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    avaliado_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("titulo"),
                "artista",
                name="album_titulo_unico_por_artista",
                violation_error_message="Este artista já tem um álbum com esse título.",
            )
        ]
        ordering = [Lower("titulo")]

    def __str__(self) -> str:
        return self.titulo
