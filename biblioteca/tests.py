from django.urls import reverse
from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework.authtoken.models import Token


class LoginTests(APITestCase):
    def setUp(self) -> None:
        self.url = reverse("api_token")
        self.user = User.objects.create_user(username="teste", password="teste123")

    # Com credenciais válidas → 200 com {"token": "<chave>"}.
    def test_login_com_credenciais_corretas_retorna_token(self):
        resposta = self.client.post(
            self.url, {"username": "teste", "password": "teste123"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertIn("token", resposta.data)

        token_do_banco = Token.objects.get(user=self.user)
        self.assertEqual(resposta.data["token"], token_do_banco.key)

    # Duas chamadas com o mesmo usuário devolvem o mesmo token.
    def test_dois_logins_devolvem_o_mesmo_token(self):
        dados = {"username": "teste", "password": "teste123"}

        primeira_chamada = self.client.post(self.url, dados, format="json")
        segunda_chamada = self.client.post(self.url, dados, format="json")

        self.assertEqual(primeira_chamada.data["token"], segunda_chamada.data["token"])
        self.assertEqual(Token.objects.count(), 1)

    # Com senha errada → 400
    def test_login_com_senha_errada_retorna_400(self):
        resposta = self.client.post(
            self.url,
            {"username": "teste", "password": "senha_errada123"},
            format="json",
        )

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("non_field_errors", resposta.data)
        self.assertFalse(Token.objects.exists())

    def test_login_sem_campos_retorna_400(self):
        resposta = self.client.post(self.url, {}, format="json")
        
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data['username'][0], 'Este campo é obrigatório.')
        self.assertEqual(resposta.data['password'][0], 'Este campo é obrigatório.')
        self.assertFalse(Token.objects.exists())
