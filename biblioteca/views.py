from django.db.models import ProtectedError
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import OpenApiParameter, extend_schema, extend_schema_view
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from biblioteca.filters import AlbumFilter, AlbumOrderingFilter
from biblioteca.models import Album, Artista
from biblioteca.serializers import AlbumSerializer, ArtistaSerializer


class ArtistaViewSet(viewsets.ModelViewSet):
    queryset = Artista.objects.all()
    serializer_class = ArtistaSerializer
    search_fields = ["nome"]

    def destroy(self, request: Request, *args, **kwargs) -> Response:
        # O on_delete=PROTECT já impede a remoção; aqui o erro só vira uma resposta.
        # Sem isso, o DRF não trata ProtectedError e a API responderia 500.
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return Response(
                {"detail": "Artista possui álbuns e não pode ser apagado."},
                status=status.HTTP_409_CONFLICT,
            )

    # O schema é deduzido do serializer_class da view, que é o de artistas. Aqui a
    # resposta é de álbuns, e filters=False porque a action não aplica ?ordering=.
    @extend_schema(responses=AlbumSerializer(many=True), filters=False)
    @action(detail=True)
    def albuns(self, request: Request, pk: str | None = None) -> Response:
        # get_object responde 404 para um id inexistente e passa pelas permissões.
        artista = self.get_object()
        # O Meta.ordering do Album já ordena por título, sem caixa (ADR 0006).
        albuns = artista.albuns.all()
        # Mesma paginação global das listas; o serializer é o dos álbuns.
        pagina = self.paginate_queryset(albuns)
        serializer = AlbumSerializer(pagina, many=True)
        return self.get_paginated_response(serializer.data)


# Só muda a documentação. Sem isto, sem_nota sairia com o tipo do campo nota (um
# inteiro de 0 a 10), e ordering não diria quais campos aceita.
@extend_schema_view(
    list=extend_schema(
        parameters=[
            OpenApiParameter(
                "sem_nota",
                str,
                enum=["true", "false"],
                description="`true`: só álbuns sem nota; `false`: só álbuns com nota.",
            ),
            OpenApiParameter(
                "ordering",
                str,
                description=(
                    "Ordena por `nota`, `ano_lancamento` ou `titulo`. "
                    "Com `-` na frente, a ordem é decrescente (ex.: `-nota`)."
                ),
            ),
        ]
    )
)
class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer
    # Troca só o OrderingFilter global: o dos álbuns desempata e ignora a caixa.
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        AlbumOrderingFilter,
    ]
    filterset_class = AlbumFilter
    search_fields = ["titulo", "artista__nome"]
    # Sem esta lista, o OrderingFilter aceitaria qualquer campo do serializer.
    ordering_fields = ["nota", "ano_lancamento", "titulo"]
