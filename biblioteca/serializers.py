from django.utils import timezone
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


ERRO_NOTA = "A nota deve ser um número inteiro de 0 a 10."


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
        # Preenchido em create e update; o valor enviado pelo cliente é ignorado.
        read_only_fields = ["avaliado_em"]
        # Aqui e não em validate_nota: o DRF só chama validate_nota depois de
        # converter o valor, e 7.5 e "abc" já falham na conversão (ADR 0010).
        extra_kwargs = {
            "nota": {
                "min_value": 0,
                "max_value": 10,
                "error_messages": {
                    "invalid": ERRO_NOTA,
                    "min_value": ERRO_NOTA,
                    "max_value": ERRO_NOTA,
                    "max_string_length": ERRO_NOTA,
                },
            }
        }

    def validate_ano_lancamento(self, valor: int | None) -> int | None:
        # O DRF chama este método também quando o cliente envia null.
        if valor is None:
            return valor
        # Calculado a cada validação e no fuso local (ADR 0002).
        ano_atual = timezone.localdate().year
        if not 1900 <= valor <= ano_atual:
            raise serializers.ValidationError(
                f"O ano de lançamento deve estar entre 1900 e {ano_atual}."
            )
        return valor

    def validate(self, attrs: dict) -> dict:
        # A regra cruza três campos, por isso fica aqui e não em validate_titulo.
        # Campo não enviado: na edição vale o da instância; na criação, só o ano
        # pode faltar, e fica None.
        titulo = attrs.get("titulo", getattr(self.instance, "titulo", None))
        artista = attrs.get("artista", getattr(self.instance, "artista", None))
        ano = attrs.get(
            "ano_lancamento", getattr(self.instance, "ano_lancamento", None)
        )

        # Com ano None, o Django gera IS NULL: "sem ano" conta como um valor (ADR 0008).
        albuns = Album.objects.filter(
            titulo__iexact=titulo, artista=artista, ano_lancamento=ano
        )
        if self.instance is not None:
            albuns = albuns.exclude(pk=self.instance.pk)
        if albuns.exists():
            if ano is None:
                final = "sem ano de lançamento"
            else:
                final = "e ano de lançamento"
            raise serializers.ValidationError(
                {"titulo": f"Este artista já tem um álbum com esse título {final}."}
            )
        return attrs

    def create(self, validated_data: dict) -> Album:
        if validated_data.get("nota") is not None:
            validated_data["avaliado_em"] = timezone.now()
        return super().create(validated_data)

    def update(self, instance: Album, validated_data: dict) -> Album:
        # Sem nota no corpo, vale a atual: nada muda em avaliado_em.
        # Aqui instance ainda tem a nota antiga; super().update() é que a troca.
        nota = validated_data.get("nota", instance.nota)
        if nota != instance.nota:
            # Nota 0 é uma avaliação; só None significa "sem nota".
            validated_data["avaliado_em"] = None if nota is None else timezone.now()
        return super().update(instance, validated_data)
