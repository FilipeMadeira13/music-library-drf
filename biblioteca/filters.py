from django_filters import rest_framework as filters

from biblioteca.models import Album


class AlbumFilter(filters.FilterSet):
    # Não é um BooleanFilter porque ele ignora valores inválidos: ?sem_nota=talvez
    # devolveria todos os álbuns em vez de 400.
    sem_nota = filters.TypedChoiceFilter(
        field_name="nota",
        lookup_expr="isnull",
        choices=[("true", "Sim"), ("false", "Não")],
        # isnull espera um bool, e o valor da URL chega como texto.
        coerce=lambda valor: valor == "true",
    )

    # Igual, e não "contém": ?genero=rock não encontra "Indie Rock". No SQLite, a
    # caixa só é ignorada em letras sem acento (ADR 0009).
    genero = filters.CharFilter(lookup_expr="iexact")

    # A ForeignKey vira um ModelChoiceFilter: ele procura o id entre os artistas
    # e, se não achar, a API responde 400 em vez de uma lista vazia.
    class Meta:
        model = Album
        fields = ["artista"]
