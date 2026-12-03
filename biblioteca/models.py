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
