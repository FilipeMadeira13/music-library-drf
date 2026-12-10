from django.db.models import ProtectedError
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from biblioteca.filters import AlbumFilter, AlbumOrderingFilter
from biblioteca.models import Album, Artista
from biblioteca.serializers import AlbumSerializer, ArtistaSerializer


class ArtistaViewSet(viewsets.ModelViewSet):
    queryset = Artista.objects.all()
    serializer_class = ArtistaSerializer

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


class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer
    # Troca só o OrderingFilter global: o dos álbuns desempata e ignora a caixa.
    filter_backends = [DjangoFilterBackend, AlbumOrderingFilter]
    filterset_class = AlbumFilter
    # Sem esta lista, o OrderingFilter aceitaria qualquer campo do serializer.
    ordering_fields = ["nota", "ano_lancamento", "titulo"]
