from django.db.models import QuerySet
from django.db.models.functions import Lower
from django_filters import rest_framework as filters
from rest_framework.filters import OrderingFilter
from rest_framework.request import Request
from rest_framework.views import APIView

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


class AlbumOrderingFilter(OrderingFilter):
    # A troca é feita aqui, e não em get_ordering, porque a API navegável usa os
    # textos de get_ordering para marcar a opção selecionada.
    def filter_queryset(
        self, request: Request, queryset: QuerySet, view: APIView
    ) -> QuerySet:
        ordering = self.get_ordering(request, queryset, view)
        if not ordering:
            return queryset  # Sem ?ordering= válido, vale o Meta.ordering.

        # Como na ordem padrão, o título ignora a caixa (ADR 0006).
        por_titulo = {
            "titulo": Lower("titulo").asc(),
            "-titulo": Lower("titulo").desc(),
        }
        campos = [por_titulo.get(campo, campo) for campo in ordering]
        # Sem um desempate único, um álbum poderia se repetir ou sumir entre páginas.
        return queryset.order_by(*campos, Lower("titulo"), "pk")
