from rest_framework.routers import DefaultRouter

from biblioteca.views import AlbumViewSet, ArtistaViewSet

router = DefaultRouter()
router.register("artistas", ArtistaViewSet, basename="artista")
router.register("albuns", AlbumViewSet, basename="album")

urlpatterns = router.urls
