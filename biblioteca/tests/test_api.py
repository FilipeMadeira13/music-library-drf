import secrets

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from biblioteca.models import Artista


class ArtistaApiTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("artista-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.artista = self.client.post(self.url, {"nome": "Rush"}, format="json")
        self.artista_url = reverse("artista-detail", args=[self.artista.data["id"]])
        # Só existe um artista, então o id seguinte não existe no banco.
        self.url_inexistente = reverse(
            "artista-detail", args=[self.artista.data["id"] + 1]
        )

    def test_criar_artista_retorna_201(self):
        self.assertEqual(self.artista.status_code, status.HTTP_201_CREATED)

    def test_criar_artista_devolve_o_artista_criado(self):
        self.assertEqual(set(self.artista.data), {"id", "nome"})
        self.assertEqual(self.artista.data["nome"], "Rush")
        self.assertTrue(Artista.objects.filter(pk=self.artista.data["id"]).exists())

    def test_procurar_artista_retorna_200(self):
        resposta = self.client.get(self.artista_url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data, {"id": self.artista.data["id"], "nome": "Rush"})

    def test_atualiza_artista_retorna_200(self):
        artista_anterior = self.client.get(self.artista_url)
        artista_atualizado = self.client.patch(
            self.artista_url, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(artista_atualizado.status_code, status.HTTP_200_OK)
        self.assertEqual(artista_anterior.data["nome"], "Rush")
        self.assertEqual(artista_atualizado.data["nome"], "Iron Maiden")

    def test_substitui_artista_com_put_retorna_200(self):
        resposta = self.client.put(
            self.artista_url, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["nome"], "Iron Maiden")
        self.assertEqual(
            Artista.objects.get(pk=self.artista.data["id"]).nome, "Iron Maiden"
        )

    def test_excluir_artista_retorna_204(self):
        resposta = self.client.delete(self.artista_url)
        artista_inexistente = self.client.get(self.artista_url)

        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(artista_inexistente.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_de_id_inexistente_retorna_404(self):
        resposta = self.client.get(self.url_inexistente)

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    def test_put_de_id_inexistente_retorna_404(self):
        resposta = self.client.put(
            self.url_inexistente, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(Artista.objects.filter(nome="Iron Maiden").exists())

    def test_delete_de_id_inexistente_retorna_404(self):
        resposta = self.client.delete(self.url_inexistente)

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Artista.objects.count(), 1)

    def test_lista_ordenada_por_nome(self):
        # "beatles" em minúscula: com ordering = ["nome"] ele iria para o fim.
        for nome in ["Yes", "beatles", "Metallica"]:
            Artista.objects.create(nome=nome)

        resposta = self.client.get(self.url)

        nomes = [artista["nome"] for artista in resposta.data["results"]]
        self.assertEqual(nomes, ["beatles", "Metallica", "Rush", "Yes"])


class ValidacaoNomeArtistaTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("artista-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.radiohead = Artista.objects.create(nome="Radiohead")
        self.rush = Artista.objects.create(nome="Rush")

    def url_detalhe(self, artista: Artista) -> str:
        return reverse("artista-detail", args=[artista.pk])

    def test_sem_nome_retorna_400(self):
        resposta = self.client.post(self.url, {}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data["nome"], ["Este campo é obrigatório."])

    def test_nome_vazio_ou_so_espacos_retorna_400(self):
        for nome in ["", "   "]:
            with self.subTest(nome=nome):
                resposta = self.client.post(self.url, {"nome": nome}, format="json")

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("nome", resposta.data)
        self.assertEqual(Artista.objects.count(), 2)

    def test_nome_duplicado_em_qualquer_caixa_retorna_400(self):
        for nome in ["Radiohead", "radiohead", "RADIOHEAD", "  Radiohead  "]:
            with self.subTest(nome=nome):
                resposta = self.client.post(self.url, {"nome": nome}, format="json")

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(
                    resposta.data, {"nome": ["Já existe um artista com esse nome."]}
                )
        self.assertEqual(Artista.objects.count(), 2)

    def test_editar_mantendo_o_proprio_nome_retorna_200(self):
        for metodo in [self.client.put, self.client.patch]:
            with self.subTest(metodo=metodo.__name__):
                resposta = metodo(
                    self.url_detalhe(self.radiohead),
                    {"nome": "Radiohead"},
                    format="json",
                )

                self.assertEqual(resposta.status_code, status.HTTP_200_OK)

    def test_editar_mudando_so_a_caixa_do_proprio_nome_retorna_200(self):
        resposta = self.client.patch(
            self.url_detalhe(self.radiohead), {"nome": "RADIOHEAD"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(Artista.objects.get(pk=self.radiohead.pk).nome, "RADIOHEAD")

    def test_editar_para_o_nome_de_outro_retorna_400(self):
        for metodo in [self.client.put, self.client.patch]:
            with self.subTest(metodo=metodo.__name__):
                resposta = metodo(
                    self.url_detalhe(self.rush), {"nome": "radiohead"}, format="json"
                )

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(
                    resposta.data, {"nome": ["Já existe um artista com esse nome."]}
                )
        self.assertEqual(Artista.objects.get(pk=self.rush.pk).nome, "Rush")


class AutenticacaoArtistaTests(APITestCase):
    """T08: /api/artistas/ só responde a quem manda um token válido."""

    def setUp(self) -> None:
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        self.token = Token.objects.create(user=user)
        self.artista = Artista.objects.create(nome="Rush")
        self.url_lista = reverse("artista-list")
        self.url_detalhe = reverse("artista-detail", args=[self.artista.pk])

    def requisicoes(self):
        # (descrição, chamada) para lista, detalhe, criação e remoção.
        return [
            ("lista", lambda: self.client.get(self.url_lista)),
            ("detalhe", lambda: self.client.get(self.url_detalhe)),
            (
                "criação",
                lambda: self.client.post(
                    self.url_lista, {"nome": "Yes"}, format="json"
                ),
            ),
            ("remoção", lambda: self.client.delete(self.url_detalhe)),
        ]

    def assert_recusa_com_401(self) -> None:
        for descricao, requisicao in self.requisicoes():
            with self.subTest(descricao):
                resposta = requisicao()

                self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
                # 401 (e não 403) porque o TokenAuthentication informa o esquema
                # esperado no header WWW-Authenticate.
                self.assertEqual(resposta["WWW-Authenticate"], "Token")

        # Nada foi criado nem apagado.
        nomes = list(Artista.objects.values_list("nome", flat=True))
        self.assertEqual(nomes, ["Rush"])

    def test_sem_header_authorization_retorna_401(self):
        self.assert_recusa_com_401()

    def test_token_invalido_retorna_401(self):
        self.client.credentials(HTTP_AUTHORIZATION="Token invalido")

        self.assert_recusa_com_401()

    def test_token_valido_e_aceito(self):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {self.token.key}")
        esperados = {
            "lista": status.HTTP_200_OK,
            "detalhe": status.HTTP_200_OK,
            "criação": status.HTTP_201_CREATED,
            "remoção": status.HTTP_204_NO_CONTENT,
        }

        for descricao, requisicao in self.requisicoes():
            with self.subTest(descricao):
                self.assertEqual(requisicao().status_code, esperados[descricao])
