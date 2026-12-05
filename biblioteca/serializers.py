from rest_framework import serializers

from biblioteca.models import Album, Artista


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


class AlbumSerializer(serializers.ModelSerializer):
    # A ForeignKey vira um PrimaryKeyRelatedField: o artista entra e sai como id.
    class Meta:
        model = Album
        fields = [
            "id",
            "titulo",
            "artista",
            "ano_lancamento",
            "genero",
            "nota",
            "avaliado_em",
        ]
        # O servidor é quem preenche avaliado_em (T15); o valor enviado é ignorado.
        read_only_fields = ["avaliado_em"]
