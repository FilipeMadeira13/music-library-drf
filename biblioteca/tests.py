import secrets

from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token

from biblioteca.models import Artista


class LoginTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("api_token")
        # Senha gerada a cada execução: só existe no banco de teste e não fica no código.
        self.senha = secrets.token_urlsafe(12)
        self.user = User.objects.create_user(username="teste", password=self.senha)

    # Com credenciais válidas → 200 com {"token": "<chave>"}.
    def test_login_com_credenciais_corretas_retorna_token(self):
        resposta = self.client.post(
            self.url, {"username": "teste", "password": self.senha}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertIn("token", resposta.data)

        token_do_banco = Token.objects.get(user=self.user)
        self.assertEqual(resposta.data["token"], token_do_banco.key)

    # Duas chamadas com o mesmo usuário devolvem o mesmo token.
    def test_dois_logins_devolvem_o_mesmo_token(self):
        dados = {"username": "teste", "password": self.senha}

        primeira_chamada = self.client.post(self.url, dados, format="json")
        segunda_chamada = self.client.post(self.url, dados, format="json")

        self.assertEqual(primeira_chamada.data["token"], segunda_chamada.data["token"])
        self.assertEqual(Token.objects.count(), 1)

    # Com senha errada → 400
    def test_login_com_senha_errada_retorna_400(self):
        resposta = self.client.post(
            self.url,
            {"username": "teste", "password": self.senha + "_errada"},
            format="json",
        )

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("non_field_errors", resposta.data)
        self.assertFalse(Token.objects.exists())

    def test_login_sem_campos_retorna_400(self):
        resposta = self.client.post(self.url, {}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data["username"][0], "Este campo é obrigatório.")
        self.assertEqual(resposta.data["password"][0], "Este campo é obrigatório.")
        self.assertFalse(Token.objects.exists())


class ArtistaModelTests(TestCase):
    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")

    def test_nome_duplicado_levanta_erro_de_integridade(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Artista.objects.create(nome="radiohead")

    def test_string_do_artista_retorna_nome(self):
        self.assertEqual(str(self.artista), "Radiohead")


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


class PaginacaoArtistaTests(APITestCase):
    def setUp(self):
        self.artistas = [
            Artista.objects.create(nome=f"Artista {i:02d}") for i in range(1, 26)
        ]
        self.url = reverse("artista-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")

    def test_estrutura_da_resposta(self):
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(set(resposta.data), {"count", "next", "previous", "results"})

    def test_primeira_pagina_tem_20_artistas(self):
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.data["count"], 25)
        self.assertEqual(len(resposta.data["results"]), 20)
        self.assertIsNotNone(resposta.data["next"])
        self.assertIsNone(resposta.data["previous"])

    def test_segunda_pagina_tem_o_resto(self):
        resposta = self.client.get(self.url, {"page": 2})

        nomes = [artista["nome"] for artista in resposta.data["results"]]
        self.assertEqual(nomes, [f"Artista {i:02d}" for i in range(21, 26)])
        self.assertIsNone(resposta.data["next"])
