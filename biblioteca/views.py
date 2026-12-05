from rest_framework import viewsets

from biblioteca.models import Album, Artista
from biblioteca.serializers import AlbumSerializer, ArtistaSerializer


class ArtistaViewSet(viewsets.ModelViewSet):
    queryset = Artista.objects.all()
    serializer_class = ArtistaSerializer


class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer
