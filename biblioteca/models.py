from django.db import models
from django.db.models.functions import Lower

from biblioteca.validators import VALIDADORES_NOTA, validar_ano_lancamento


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
    artista = models.ForeignKey(
        Artista, on_delete=models.PROTECT, related_name="albuns"
    )
    ano_lancamento = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=[validar_ano_lancamento]
    )
    genero = models.CharField(max_length=100, blank=True)
    nota = models.PositiveSmallIntegerField(
        null=True, blank=True, validators=VALIDADORES_NOTA
    )
    avaliado_em = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                Lower("titulo"),
                "artista",
                "ano_lancamento",
                name="album_titulo_ano_unico_por_artista",
                violation_error_message=(
                    "Este artista já tem um álbum com esse título e ano de lançamento."
                ),
            ),
            # No SQL, dois NULL não são iguais: a constraint acima não barra
            # álbuns repetidos sem ano (ADR 0008).
            models.UniqueConstraint(
                Lower("titulo"),
                "artista",
                condition=models.Q(ano_lancamento__isnull=True),
                name="album_titulo_sem_ano_unico_por_artista",
                violation_error_message=(
                    "Este artista já tem um álbum com esse título sem ano de "
                    "lançamento."
                ),
            ),
        ]
        # O pk desempata títulos iguais, para a paginação não repetir nem pular álbuns.
        ordering = [Lower("titulo"), "pk"]

    def __str__(self) -> str:
        return self.titulo
