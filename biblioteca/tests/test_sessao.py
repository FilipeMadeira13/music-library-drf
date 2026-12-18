import secrets

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APIClient, APITestCase

from biblioteca.models import Album, Artista


class LoginPorSessaoTests(APITestCase):
    """T28: login por sessão e API navegável."""

    def setUp(self) -> None:
        self.senha = secrets.token_urlsafe(12)
        self.user = User.objects.create_user(username="teste", password=self.senha)
        self.url_login = reverse("rest_framework:login")
        self.url_albuns = reverse("album-list")

    def test_pagina_de_login_responde_200(self):
        """A página de login abre sem credencial."""
        resposta = self.client.get("/api-auth/login/")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertContains(resposta, 'name="password"')

    def test_sem_credencial_o_navegador_recebe_401(self):
        """Sem credencial, pedir HTML também responde 401, e não 403."""
        resposta = self.client.get(self.url_albuns, HTTP_ACCEPT="text/html")

        self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(resposta["WWW-Authenticate"], "Token")

    def test_login_pelo_formulario_abre_a_api_navegavel(self):
        """Depois do login pelo formulário, a lista de álbuns abre em HTML."""
        artista = Artista.objects.create(nome="Radiohead")
        Album.objects.create(titulo="OK Computer", artista=artista)

        login = self.client.post(
            f"{self.url_login}?next={self.url_albuns}",
            {"username": "teste", "password": self.senha},
            format="multipart",
        )
        self.assertRedirects(login, self.url_albuns)

        resposta = self.client.get(self.url_albuns, HTTP_ACCEPT="text/html")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertTrue(resposta["Content-Type"].startswith("text/html"))
        self.assertContains(resposta, "OK Computer")


class CsrfTests(APITestCase):
    """T28: a escrita por sessão exige CSRF; por token, não."""

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        self.url = reverse("artista-list")
        # O cliente de teste desliga a checagem de CSRF por padrão.
        self.client = APIClient(enforce_csrf_checks=True)

    def test_post_por_sessao_sem_csrf_retorna_403(self):
        """Com sessão e sem o token de CSRF, o POST responde 403 e nada é criado."""
        self.client.force_login(self.user)

        resposta = self.client.post(self.url, {"nome": "Rush"}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_403_FORBIDDEN)
        self.assertIn("CSRF", resposta.data["detail"])
        self.assertFalse(Artista.objects.exists())

    def test_post_por_sessao_com_csrf_cria_o_artista(self):
        """Com sessão e o token de CSRF da página, o POST responde 201."""
        self.client.force_login(self.user)
        # A página HTML tem um formulário, então a resposta traz o cookie de CSRF.
        self.client.get(self.url, HTTP_ACCEPT="text/html")

        resposta = self.client.post(
            self.url,
            {"nome": "Rush"},
            format="json",
            HTTP_X_CSRFTOKEN=self.client.cookies["csrftoken"].value,
        )

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)

    def test_post_por_token_dispensa_csrf(self):
        """Com o header Authorization, o POST responde 201 sem CSRF."""
        token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

        resposta = self.client.post(self.url, {"nome": "Rush"}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)


class SwaggerUITests(APITestCase):
    """T30: Swagger UI em /api/docs/."""

    def setUp(self) -> None:
        self.user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        self.url = reverse("swagger_ui")

    def test_logado_por_sessao_abre_o_swagger_em_html(self):
        """Com sessão, /api/docs/ responde 200 em HTML ligado ao schema da API."""
        self.client.force_login(self.user)
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertTrue(resposta["Content-Type"].startswith("text/html"))
        self.assertContains(resposta, reverse("schema"))

    def test_sem_credencial_retorna_401(self):
        """Sem credencial, /api/docs/ responde 401 pedindo token."""
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(resposta["WWW-Authenticate"], "Token")
