from rest_framework import viewsets

from biblioteca.models import Artista
from biblioteca.serializers import ArtistaSerializer


class ArtistaViewSet(viewsets.ModelViewSet):
    queryset = Artista.objects.all()
    serializer_class = ArtistaSerializer
