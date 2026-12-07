import secrets

from django.contrib.auth.models import User
from django.urls import reverse
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase


class LoginTests(APITestCase):
    """T04: obtenção do token em POST /api/token/."""

    def setUp(self) -> None:
        self.url = reverse("api_token")
        # Senha gerada a cada execução: só existe no banco de teste e não fica no código.
        self.senha = secrets.token_urlsafe(12)
        self.user = User.objects.create_user(username="teste", password=self.senha)

    def test_login_com_credenciais_corretas_retorna_token(self):
        """Credenciais válidas respondem 200 com o token gravado no banco."""
        resposta = self.client.post(
            self.url, {"username": "teste", "password": self.senha}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertIn("token", resposta.data)

        token_do_banco = Token.objects.get(user=self.user)
        self.assertEqual(resposta.data["token"], token_do_banco.key)

    def test_dois_logins_devolvem_o_mesmo_token(self):
        """Dois logins do mesmo usuário devolvem o mesmo token, sem criar outro."""
        dados = {"username": "teste", "password": self.senha}

        primeira_chamada = self.client.post(self.url, dados, format="json")
        segunda_chamada = self.client.post(self.url, dados, format="json")

        self.assertEqual(primeira_chamada.data["token"], segunda_chamada.data["token"])
        self.assertEqual(Token.objects.count(), 1)

    def test_login_com_senha_errada_retorna_400(self):
        """Senha errada responde 400 e não cria token."""
        resposta = self.client.post(
            self.url,
            {"username": "teste", "password": self.senha + "_errada"},
            format="json",
        )

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("non_field_errors", resposta.data)
        self.assertFalse(Token.objects.exists())

    def test_login_sem_campos_retorna_400(self):
        """Sem username e password, responde 400 indicando os dois campos."""
        resposta = self.client.post(self.url, {}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data["username"][0], "Este campo é obrigatório.")
        self.assertEqual(resposta.data["password"][0], "Este campo é obrigatório.")
        self.assertFalse(Token.objects.exists())
