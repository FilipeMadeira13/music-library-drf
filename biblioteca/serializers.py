from rest_framework import serializers

from biblioteca.models import Artista


class ArtistaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Artista
        fields = ["id", "nome"]

    def validate_nome(self, valor: str) -> str:
        # O DRF não gera validador para UniqueConstraint(Lower("nome")),
        # então a checagem sem diferenciar caixa fica aqui.
        artistas = Artista.objects.filter(nome__iexact=valor)
        if self.instance is not None:
            artistas = artistas.exclude(pk=self.instance.pk)
        if artistas.exists():
            raise serializers.ValidationError("Já existe um artista com esse nome.")
        return valor
