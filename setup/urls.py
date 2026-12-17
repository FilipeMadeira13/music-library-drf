from django.contrib import admin
from django.urls import include, path
from drf_spectacular.views import SpectacularAPIView
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/token/", obtain_auth_token, name="api_token"),
    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    # Login e logout por sessão, para usar a API navegável no navegador.
    path("api-auth/", include("rest_framework.urls")),
    path("api/", include("biblioteca.urls")),
]
