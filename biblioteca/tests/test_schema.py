import secrets
import tempfile
from pathlib import Path

from django.contrib.auth.models import User
from django.core.management import call_command
from django.test import SimpleTestCase
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase


class ComandoSpectacularTests(SimpleTestCase):
    """T29: geração do schema pelo manage.py."""

    def test_schema_valido_sem_erros_nem_avisos(self):
        """O comando valida o schema e falharia com qualquer aviso."""
        with tempfile.TemporaryDirectory() as pasta:
            arquivo = Path(pasta) / "schema.yaml"

            call_command(
                "spectacular", validate=True, fail_on_warn=True, file=str(arquivo)
            )

            self.assertTrue(arquivo.read_text().startswith("openapi:"))


class SchemaApiTests(APITestCase):
    """T29: schema OpenAPI em /api/schema/."""

    def setUp(self) -> None:
        self.url = reverse("schema")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def obter_schema(self) -> dict:
        resposta = self.client.get(self.url, {"format": "json"})
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        return resposta.json()

    def parametros(self, caminho: str) -> dict:
        # Os parâmetros do GET, indexados pelo nome.
        parametros = self.obter_schema()["paths"][caminho]["get"]["parameters"]
        return {parametro["name"]: parametro for parametro in parametros}

    def test_sem_credencial_retorna_401(self):
        """Sem credencial, o schema responde 401."""
        self.client.credentials()

        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_lista_todos_os_paths(self):
        """Com token, o schema traz todos os endpoints da API."""
        caminhos = self.obter_schema()["paths"]

        for caminho in [
            "/api/artistas/",
            "/api/artistas/{id}/",
            "/api/artistas/{id}/albuns/",
            "/api/albuns/",
            "/api/albuns/{id}/",
            "/api/token/",
        ]:
            with self.subTest(caminho):
                self.assertIn(caminho, caminhos)

    def test_lista_de_albuns_documenta_os_parametros(self):
        """A lista de álbuns documenta filtros e ordenação, com os tipos certos."""
        parametros = self.parametros("/api/albuns/")

        self.assertEqual(parametros["artista"]["schema"]["type"], "integer")
        self.assertEqual(parametros["genero"]["schema"]["type"], "string")
        self.assertEqual(
            parametros["sem_nota"]["schema"],
            {"type": "string", "enum": ["false", "true"]},
        )
        for campo in ["nota", "ano_lancamento", "titulo"]:
            with self.subTest(campo):
                self.assertIn(f"`{campo}`", parametros["ordering"]["description"])

    def test_albuns_do_artista_e_uma_lista_paginada_de_albuns(self):
        """/api/artistas/{id}/albuns/ devolve álbuns paginados, sem filtros."""
        caminho = "/api/artistas/{id}/albuns/"
        schema = self.obter_schema()
        resposta = schema["paths"][caminho]["get"]["responses"]["200"]

        self.assertEqual(
            resposta["content"]["application/json"]["schema"],
            {"$ref": "#/components/schemas/PaginatedAlbumList"},
        )
        self.assertEqual(
            schema["components"]["schemas"]["PaginatedAlbumList"]["properties"][
                "results"
            ]["items"],
            {"$ref": "#/components/schemas/Album"},
        )
        # A action não aplica os filtros da view, então ?ordering= não aparece.
        self.assertEqual(set(self.parametros(caminho)), {"id", "page"})

    def test_avaliado_em_e_somente_leitura(self):
        """avaliado_em aparece como readOnly."""
        album = self.obter_schema()["components"]["schemas"]["Album"]

        self.assertIs(album["properties"]["avaliado_em"]["readOnly"], True)

    def test_declara_token_e_sessao_como_seguranca(self):
        """O schema declara a autenticação por token e por sessão."""
        esquemas = self.obter_schema()["components"]["securitySchemes"]

        self.assertEqual(set(esquemas), {"tokenAuth", "cookieAuth"})
