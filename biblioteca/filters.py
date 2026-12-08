from django_filters import rest_framework as filters

from biblioteca.models import Album


class AlbumFilter(filters.FilterSet):
    # A ForeignKey vira um ModelChoiceFilter: ele procura o id entre os artistas
    # e, se não achar, a API responde 400 em vez de uma lista vazia.
    class Meta:
        model = Album
        fields = ["artista"]
