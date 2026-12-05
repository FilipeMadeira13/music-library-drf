from rest_framework.routers import DefaultRouter

from biblioteca.views import AlbumViewSet, ArtistaViewSet

router = DefaultRouter()
router.register("artistas", ArtistaViewSet)
router.register("albuns", AlbumViewSet)

urlpatterns = router.urls
