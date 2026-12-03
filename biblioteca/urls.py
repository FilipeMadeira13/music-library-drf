from rest_framework.routers import DefaultRouter

from biblioteca.views import ArtistaViewSet

router = DefaultRouter()
router.register("artistas", ArtistaViewSet)

urlpatterns = router.urls
