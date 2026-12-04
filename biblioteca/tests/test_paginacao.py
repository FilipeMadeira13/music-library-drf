import secrets

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from biblioteca.models import Artista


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
