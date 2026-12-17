from django.contrib import admin
from django.urls import include, path
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/token/", obtain_auth_token, name="api_token"),
    # Login e logout por sessão, para usar a API navegável no navegador.
    path("api-auth/", include("rest_framework.urls")),
    path("api/", include("biblioteca.urls")),
]
