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
