import secrets
from datetime import UTC, datetime
from unittest.mock import patch

from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from biblioteca.models import Album, Artista


class ArtistaApiTests(APITestCase):
    """T06: CRUD de /api/artistas/."""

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
        """POST com um nome válido responde 201."""
        self.assertEqual(self.artista.status_code, status.HTTP_201_CREATED)

    def test_criar_artista_devolve_o_artista_criado(self):
        """POST devolve só id e nome, e o artista fica gravado no banco."""
        self.assertEqual(set(self.artista.data), {"id", "nome"})
        self.assertEqual(self.artista.data["nome"], "Rush")
        self.assertTrue(Artista.objects.filter(pk=self.artista.data["id"]).exists())

    def test_procurar_artista_retorna_200(self):
        """GET no detalhe responde 200 com o id e o nome do artista."""
        resposta = self.client.get(self.artista_url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data, {"id": self.artista.data["id"], "nome": "Rush"})

    def test_atualiza_artista_retorna_200(self):
        """PATCH troca o nome do artista e responde 200 com o nome novo."""
        artista_anterior = self.client.get(self.artista_url)
        artista_atualizado = self.client.patch(
            self.artista_url, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(artista_atualizado.status_code, status.HTTP_200_OK)
        self.assertEqual(artista_anterior.data["nome"], "Rush")
        self.assertEqual(artista_atualizado.data["nome"], "Iron Maiden")

    def test_substitui_artista_com_put_retorna_200(self):
        """PUT troca o nome do artista na resposta e no banco."""
        resposta = self.client.put(
            self.artista_url, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["nome"], "Iron Maiden")
        self.assertEqual(
            Artista.objects.get(pk=self.artista.data["id"]).nome, "Iron Maiden"
        )

    def test_excluir_artista_retorna_204(self):
        """DELETE responde 204, e o GET seguinte do mesmo artista dá 404."""
        resposta = self.client.delete(self.artista_url)
        artista_inexistente = self.client.get(self.artista_url)

        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(artista_inexistente.status_code, status.HTTP_404_NOT_FOUND)

    def test_get_de_id_inexistente_retorna_404(self):
        """GET de um id que não existe responde 404."""
        resposta = self.client.get(self.url_inexistente)

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    def test_put_de_id_inexistente_retorna_404(self):
        """PUT em um id que não existe responde 404 e não cria o artista."""
        resposta = self.client.put(
            self.url_inexistente, {"nome": "Iron Maiden"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertFalse(Artista.objects.filter(nome="Iron Maiden").exists())

    def test_delete_de_id_inexistente_retorna_404(self):
        """DELETE de um id que não existe responde 404 e não apaga ninguém."""
        resposta = self.client.delete(self.url_inexistente)

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Artista.objects.count(), 1)

    def test_lista_ordenada_por_nome(self):
        """A lista vem em ordem de nome, sem diferenciar caixa (ADR 0005)."""
        # "beatles" em minúscula: com ordering = ["nome"] ele iria para o fim.
        for nome in ["Yes", "beatles", "Metallica"]:
            Artista.objects.create(nome=nome)

        resposta = self.client.get(self.url)

        nomes = [artista["nome"] for artista in resposta.data["results"]]
        self.assertEqual(nomes, ["beatles", "Metallica", "Rush", "Yes"])


class ValidacaoNomeArtistaTests(APITestCase):
    """T07: nome do artista obrigatório e único, sem diferenciar caixa."""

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
        """POST sem o campo nome responde 400 com a mensagem de obrigatório."""
        resposta = self.client.post(self.url, {}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data["nome"], ["Este campo é obrigatório."])

    def test_nome_vazio_ou_so_espacos_retorna_400(self):
        """Nome vazio ou só com espaços responde 400 e não cria o artista."""
        for nome in ["", "   "]:
            with self.subTest(nome=nome):
                resposta = self.client.post(self.url, {"nome": nome}, format="json")

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertIn("nome", resposta.data)
        self.assertEqual(Artista.objects.count(), 2)

    def test_nome_duplicado_em_qualquer_caixa_retorna_400(self):
        """Nome repetido é recusado, mesmo com outra caixa ou espaços em volta."""
        for nome in ["Radiohead", "radiohead", "RADIOHEAD", "  Radiohead  "]:
            with self.subTest(nome=nome):
                resposta = self.client.post(self.url, {"nome": nome}, format="json")

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(
                    resposta.data, {"nome": ["Já existe um artista com esse nome."]}
                )
        self.assertEqual(Artista.objects.count(), 2)

    def test_editar_mantendo_o_proprio_nome_retorna_200(self):
        """Reenviar o próprio nome por PUT ou PATCH não conta como duplicado."""
        for metodo in [self.client.put, self.client.patch]:
            with self.subTest(metodo=metodo.__name__):
                resposta = metodo(
                    self.url_detalhe(self.radiohead),
                    {"nome": "Radiohead"},
                    format="json",
                )

                self.assertEqual(resposta.status_code, status.HTTP_200_OK)

    def test_editar_mudando_so_a_caixa_do_proprio_nome_retorna_200(self):
        """O artista pode mudar só a caixa do próprio nome."""
        resposta = self.client.patch(
            self.url_detalhe(self.radiohead), {"nome": "RADIOHEAD"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(Artista.objects.get(pk=self.radiohead.pk).nome, "RADIOHEAD")

    def test_editar_para_o_nome_de_outro_retorna_400(self):
        """PUT ou PATCH para o nome de outro artista dá 400 e nada muda."""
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
        """Sem o header Authorization, todas as requisições respondem 401."""
        self.assert_recusa_com_401()

    def test_token_invalido_retorna_401(self):
        """Com um token que não existe, todas as requisições respondem 401."""
        self.client.credentials(HTTP_AUTHORIZATION="Token invalido")

        self.assert_recusa_com_401()

    def test_token_valido_e_aceito(self):
        """Com um token válido, cada requisição responde seu status de sucesso."""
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


class ProtecaoArtistaTests(APITestCase):
    """T16: artista com álbuns não pode ser apagado."""

    def setUp(self) -> None:
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.albuns = [
            Album.objects.create(titulo=titulo, artista=self.rush)
            for titulo in ["2112", "Signals"]
        ]
        self.url_detalhe = reverse("artista-detail", args=[self.rush.pk])

    def test_apagar_artista_com_albuns_retorna_409(self):
        """DELETE de um artista com álbuns responde 409 com a mensagem em detail."""
        resposta = self.client.delete(self.url_detalhe)

        self.assertEqual(resposta.status_code, status.HTTP_409_CONFLICT)
        self.assertEqual(
            resposta.data,
            {"detail": "Artista possui álbuns e não pode ser apagado."},
        )

    def test_409_mantem_artista_e_albuns(self):
        """Depois do 409, o artista e os álbuns continuam no banco."""
        resposta = self.client.delete(self.url_detalhe)

        self.assertEqual(resposta.status_code, status.HTTP_409_CONFLICT)
        self.assertTrue(Artista.objects.filter(pk=self.rush.pk).exists())
        self.assertCountEqual(Album.objects.all(), self.albuns)

    def test_apagar_artista_depois_dos_albuns_retorna_204(self):
        """Só depois de apagar o último álbum o DELETE do artista responde 204."""
        for album in self.albuns:
            recusado = self.client.delete(self.url_detalhe)
            self.assertEqual(recusado.status_code, status.HTTP_409_CONFLICT)
            self.client.delete(reverse("album-detail", args=[album.pk]))

        resposta = self.client.delete(self.url_detalhe)

        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Artista.objects.filter(pk=self.rush.pk).exists())


class AlbumApiTests(APITestCase):
    """T10: CRUD de /api/albuns/."""

    def setUp(self) -> None:
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.yes = Artista.objects.create(nome="Yes")
        self.album = Album.objects.create(
            titulo="Moving Pictures",
            artista=self.rush,
            ano_lancamento=1981,
            genero="Rock",
        )
        self.url = reverse("album-list")
        self.url_detalhe = reverse("album-detail", args=[self.album.pk])
        # Só existe um álbum, então o id seguinte não existe no banco.
        self.url_inexistente = reverse("album-detail", args=[self.album.pk + 1])
        self.dados = {
            "titulo": "2112",
            "artista": self.rush.pk,
            "ano_lancamento": 1976,
            "genero": "Rock",
        }

    def test_criar_album_retorna_201_com_o_album_criado(self):
        """POST responde 201 com todos os campos e grava o álbum no banco."""
        resposta = self.client.post(self.url, self.dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertEqual(
            set(resposta.data),
            {
                "id",
                "titulo",
                "artista",
                "ano_lancamento",
                "genero",
                "nota",
                "avaliado_em",
            },
        )
        album = Album.objects.get(pk=resposta.data["id"])
        self.assertEqual(album.titulo, "2112")
        self.assertEqual(album.artista, self.rush)

    def test_artista_e_enviado_e_devolvido_como_id(self):
        """O campo artista é um id na criação e no detalhe, não um objeto."""
        resposta = self.client.post(self.url, self.dados, format="json")
        detalhe = self.client.get(self.url_detalhe)

        self.assertEqual(resposta.data["artista"], self.rush.pk)
        self.assertEqual(detalhe.data["artista"], self.rush.pk)

    def test_procurar_album_retorna_200(self):
        """GET no detalhe responde 200 com o id e o título do álbum."""
        resposta = self.client.get(self.url_detalhe)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["id"], self.album.pk)
        self.assertEqual(resposta.data["titulo"], "Moving Pictures")

    def test_lista_paginada_retorna_200(self):
        """GET na lista responde 200 no formato paginado do DRF."""
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(set(resposta.data), {"count", "next", "previous", "results"})
        self.assertEqual(resposta.data["count"], 1)

    def test_lista_ordenada_por_titulo_sem_diferenciar_caixa(self):
        """A lista vem em ordem de título, sem diferenciar caixa (ADR 0006)."""
        # "abacab" em minúscula: com ordering = ["titulo"] ele iria para o fim.
        for titulo in ["Signals", "abacab", "Fragile"]:
            Album.objects.create(titulo=titulo, artista=self.yes)

        resposta = self.client.get(self.url)

        titulos = [album["titulo"] for album in resposta.data["results"]]
        self.assertEqual(titulos, ["abacab", "Fragile", "Moving Pictures", "Signals"])

    def test_substitui_album_com_put_retorna_200(self):
        """PUT troca o título e o artista do álbum na resposta e no banco."""
        dados = {**self.dados, "titulo": "Fragile", "artista": self.yes.pk}

        resposta = self.client.put(self.url_detalhe, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["titulo"], "Fragile")
        self.assertEqual(resposta.data["artista"], self.yes.pk)
        self.album.refresh_from_db()
        self.assertEqual(self.album.titulo, "Fragile")
        self.assertEqual(self.album.artista, self.yes)

    def test_atualiza_album_com_patch_retorna_200(self):
        """PATCH muda só o campo enviado e mantém os outros."""
        resposta = self.client.patch(
            self.url_detalhe, {"genero": "Progressivo"}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["genero"], "Progressivo")
        # O PATCH não mexe nos outros campos.
        self.assertEqual(resposta.data["titulo"], "Moving Pictures")
        self.assertEqual(resposta.data["ano_lancamento"], 1981)

    def test_excluir_album_retorna_204(self):
        """DELETE responde 204 e apaga o álbum do banco."""
        resposta = self.client.delete(self.url_detalhe)

        self.assertEqual(resposta.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Album.objects.filter(pk=self.album.pk).exists())

    def test_id_inexistente_retorna_404(self):
        """GET, PUT, PATCH e DELETE de um id que não existe respondem 404."""
        requisicoes = {
            "get": lambda: self.client.get(self.url_inexistente),
            "put": lambda: self.client.put(
                self.url_inexistente, self.dados, format="json"
            ),
            "patch": lambda: self.client.patch(
                self.url_inexistente, {"genero": "Pop"}, format="json"
            ),
            "delete": lambda: self.client.delete(self.url_inexistente),
        }

        for metodo, requisicao in requisicoes.items():
            with self.subTest(metodo):
                self.assertEqual(requisicao().status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Album.objects.count(), 1)

    def test_avaliado_em_enviado_pelo_cliente_e_ignorado(self):
        """avaliado_em é somente leitura: POST e PATCH ignoram o valor enviado."""
        enviado = "2020-01-01T12:00:00Z"
        criacao = self.client.post(
            self.url, {**self.dados, "avaliado_em": enviado}, format="json"
        )
        edicao = self.client.patch(
            self.url_detalhe, {"avaliado_em": enviado}, format="json"
        )

        self.assertEqual(criacao.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(criacao.data["avaliado_em"])
        self.assertIsNone(Album.objects.get(pk=criacao.data["id"]).avaliado_em)
        self.assertEqual(edicao.status_code, status.HTTP_200_OK)
        self.assertIsNone(edicao.data["avaliado_em"])
        self.album.refresh_from_db()
        self.assertIsNone(self.album.avaliado_em)


class AutenticacaoAlbumTests(APITestCase):
    """T10: /api/albuns/ sem token responde 401."""

    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Rush")
        self.album = Album.objects.create(titulo="2112", artista=self.artista)
        url_lista = reverse("album-list")
        url_detalhe = reverse("album-detail", args=[self.album.pk])
        dados = {"titulo": "Signals", "artista": self.artista.pk}
        self.requisicoes = {
            "lista": lambda: self.client.get(url_lista),
            "detalhe": lambda: self.client.get(url_detalhe),
            "criação": lambda: self.client.post(url_lista, dados, format="json"),
            "put": lambda: self.client.put(url_detalhe, dados, format="json"),
            "patch": lambda: self.client.patch(
                url_detalhe, {"genero": "Rock"}, format="json"
            ),
            "remoção": lambda: self.client.delete(url_detalhe),
        }

    def test_sem_token_retorna_401(self):
        """Sem token, toda requisição responde 401 e nada muda no banco."""
        for descricao, requisicao in self.requisicoes.items():
            with self.subTest(descricao):
                resposta = requisicao()

                self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)
                self.assertEqual(resposta["WWW-Authenticate"], "Token")

        # Nada foi criado, alterado nem apagado.
        self.assertEqual(
            list(Album.objects.values_list("titulo", "genero")), [("2112", "")]
        )


class CamposObrigatoriosAlbumTests(APITestCase):
    """T11: só título e artista são obrigatórios no álbum."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")

    def test_sem_titulo_retorna_400(self):
        """POST sem título responde 400 só com a chave titulo."""
        resposta = self.client.post(self.url, {"artista": self.rush.pk}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data, {"titulo": ["Este campo é obrigatório."]})
        self.assertFalse(Album.objects.exists())

    def test_sem_artista_retorna_400(self):
        """POST sem artista responde 400 só com a chave artista."""
        resposta = self.client.post(self.url, {"titulo": "2112"}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data, {"artista": ["Este campo é obrigatório."]})
        self.assertFalse(Album.objects.exists())

    def test_artista_inexistente_retorna_400(self):
        """POST com o id de um artista que não existe dá 400 na chave artista."""
        # Só existe um artista, então o id seguinte não existe no banco.
        dados = {"titulo": "2112", "artista": self.rush.pk + 1}

        resposta = self.client.post(self.url, dados, format="json")

        # 400 e não 404: a URL existe, o que está errado é um campo do corpo.
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(set(resposta.data), {"artista"})
        self.assertFalse(Album.objects.exists())

    def test_so_titulo_e_artista_retorna_201(self):
        """Só com título e artista, o álbum é criado com os outros campos vazios."""
        dados = {"titulo": "2112", "artista": self.rush.pk}

        resposta = self.client.post(self.url, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(resposta.data["ano_lancamento"])
        self.assertIsNone(resposta.data["nota"])
        self.assertIsNone(resposta.data["avaliado_em"])
        self.assertEqual(resposta.data["genero"], "")


class AnoLancamentoAlbumTests(APITestCase):
    """T12: o ano de lançamento vai de 1900 até o ano atual, no fuso local."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.ano_atual = timezone.localdate().year

    def criar_album(self, ano: int | None):
        dados = {
            "titulo": "2112",
            "artista": self.rush.pk,
            "ano_lancamento": ano,
        }
        return self.client.post(self.url, dados, format="json")

    def test_anos_nos_limites_sao_aceitos(self):
        """1900 e o ano atual são aceitos."""
        for ano in [1900, self.ano_atual]:
            with self.subTest(ano=ano):
                resposta = self.criar_album(ano)

                self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
                self.assertEqual(resposta.data["ano_lancamento"], ano)

    def test_anos_fora_dos_limites_retornam_400(self):
        """1899 e o ano que vem respondem 400 só com a chave ano_lancamento."""
        mensagem = f"O ano de lançamento deve estar entre 1900 e {self.ano_atual}."
        for ano in [1899, self.ano_atual + 1]:
            with self.subTest(ano=ano):
                resposta = self.criar_album(ano)

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(resposta.data, {"ano_lancamento": [mensagem]})
        self.assertFalse(Album.objects.exists())

    def test_ano_nulo_e_aceito(self):
        """O ano pode ser enviado como null."""
        resposta = self.criar_album(None)

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(resposta.data["ano_lancamento"])

    def test_ano_ausente_e_aceito(self):
        """O ano pode ficar fora do corpo da requisição."""
        dados = {"titulo": "2112", "artista": self.rush.pk}

        resposta = self.client.post(self.url, dados, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertIsNone(resposta.data["ano_lancamento"])

    def test_editar_para_ano_invalido_retorna_400(self):
        """PATCH com ano inválido responde 400 e mantém o ano anterior."""
        album = Album.objects.create(
            titulo="2112", artista=self.rush, ano_lancamento=1976
        )
        url_detalhe = reverse("album-detail", args=[album.pk])

        resposta = self.client.patch(
            url_detalhe, {"ano_lancamento": 1899}, format="json"
        )

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn("ano_lancamento", resposta.data)
        album.refresh_from_db()
        self.assertEqual(album.ano_lancamento, 1976)

    def test_ano_atual_vira_na_meia_noite_local(self):
        """O ano que vem só é aceito depois da meia-noite em Fortaleza."""
        ano_que_vem = self.ano_atual + 1
        # Fortaleza é UTC-3: 2h59 em UTC ainda são 23h59 de 31/12 no fuso local.
        antes = datetime(ano_que_vem, 1, 1, 2, 59, tzinfo=UTC)
        depois = datetime(ano_que_vem, 1, 1, 3, 0, tzinfo=UTC)

        with patch("django.utils.timezone.now", return_value=antes):
            recusado = self.criar_album(ano_que_vem)
        with patch("django.utils.timezone.now", return_value=depois):
            aceito = self.criar_album(ano_que_vem)

        self.assertEqual(recusado.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(aceito.status_code, status.HTTP_201_CREATED)


class NotaAlbumTests(APITestCase):
    """T14: a nota é um número inteiro de 0 a 10, opcional."""

    ERRO = {"nota": ["A nota deve ser um número inteiro de 0 a 10."]}

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")

    def criar_album(self, **campos):
        dados = {"titulo": "2112", "artista": self.rush.pk, **campos}
        return self.client.post(self.url, dados, format="json")

    def test_notas_inteiras_de_0_a_10_sao_aceitas(self):
        """Cada inteiro de 0 a 10 é aceito e devolvido como número."""
        for nota in range(11):
            with self.subTest(nota=nota):
                # Um título por nota, para não esbarrar na unicidade (T13).
                resposta = self.criar_album(titulo=f"Álbum {nota}", nota=nota)

                self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
                self.assertEqual(resposta.json()["nota"], nota)

    def test_nota_nula_ou_ausente_e_aceita(self):
        """Sem nota, o álbum é criado como "quero ouvir"."""
        for titulo, campos in [("Nula", {"nota": None}), ("Ausente", {})]:
            with self.subTest(titulo=titulo):
                resposta = self.criar_album(titulo=titulo, **campos)

                self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
                self.assertIsNone(resposta.data["nota"])

    def test_notas_invalidas_retornam_400(self):
        """Nota quebrada, fora do intervalo ou que não é número responde 400."""
        for nota in [0.5, 7.3, 7.5, "7.5", 10.5, 11, -1, "abc", "1" * 1001]:
            with self.subTest(nota=nota):
                resposta = self.criar_album(nota=nota)

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(resposta.data, self.ERRO)
        self.assertFalse(Album.objects.exists())

    def test_editar_para_nota_invalida_retorna_400(self):
        """PATCH com nota quebrada responde 400 e mantém a nota anterior."""
        album = Album.objects.create(titulo="2112", artista=self.rush, nota=7)
        url_detalhe = reverse("album-detail", args=[album.pk])

        resposta = self.client.patch(url_detalhe, {"nota": 7.5}, format="json")

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(resposta.data, self.ERRO)
        album.refresh_from_db()
        self.assertEqual(album.nota, 7)


class AvaliadoEmAlbumTests(APITestCase):
    """T15: avaliado_em guarda quando a nota atual foi dada."""

    ANTES = datetime(2026, 1, 10, 12, 0, tzinfo=UTC)
    AGORA = datetime(2026, 2, 20, 12, 0, tzinfo=UTC)

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.sem_nota = Album.objects.create(titulo="Signals", artista=self.rush)
        self.com_nota = Album.objects.create(
            titulo="2112", artista=self.rush, nota=7, avaliado_em=self.ANTES
        )

    def criar_album(self, **campos) -> Album:
        """Cria um álbum pela API às AGORA e o devolve como está no banco."""
        dados = {"titulo": "Hemispheres", "artista": self.rush.pk, **campos}
        with patch("django.utils.timezone.now", return_value=self.AGORA):
            resposta = self.client.post(self.url, dados, format="json")
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        return Album.objects.get(pk=resposta.data["id"])

    def editar_album(self, album: Album, **campos) -> None:
        """Edita o álbum pela API às AGORA e o recarrega do banco."""
        url_detalhe = reverse("album-detail", args=[album.pk])
        with patch("django.utils.timezone.now", return_value=self.AGORA):
            resposta = self.client.patch(url_detalhe, campos, format="json")
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        album.refresh_from_db()

    def test_criar_com_nota_grava_a_hora(self):
        """Criar com nota preenche avaliado_em; a nota 0 também conta."""
        for nota in [0, 8]:
            with self.subTest(nota=nota):
                album = self.criar_album(titulo=f"Álbum {nota}", nota=nota)

                self.assertEqual(album.avaliado_em, self.AGORA)

    def test_criar_sem_nota_deixa_nulo(self):
        """Criar sem nota, ou com nota null, deixa avaliado_em nulo."""
        for titulo, campos in [("Ausente", {}), ("Nula", {"nota": None})]:
            with self.subTest(titulo=titulo):
                album = self.criar_album(titulo=titulo, **campos)

                self.assertIsNone(album.avaliado_em)

    def test_dar_a_primeira_nota_grava_a_hora(self):
        """Dar nota a um álbum que não tinha preenche avaliado_em."""
        self.editar_album(self.sem_nota, nota=0)

        self.assertEqual(self.sem_nota.avaliado_em, self.AGORA)

    def test_mudar_a_nota_grava_a_hora_nova(self):
        """Trocar 7 por 8 atualiza avaliado_em."""
        self.editar_album(self.com_nota, nota=8)

        self.assertEqual(self.com_nota.nota, 8)
        self.assertEqual(self.com_nota.avaliado_em, self.AGORA)

    def test_reenviar_a_mesma_nota_nao_muda_a_hora(self):
        """Reenviar a nota 7, como número ou texto, mantém avaliado_em."""
        for nota in [7, "7"]:
            with self.subTest(nota=nota):
                self.editar_album(self.com_nota, nota=nota)

                self.assertEqual(self.com_nota.avaliado_em, self.ANTES)

    def test_editar_outro_campo_nao_muda_a_hora(self):
        """PATCH sem nota mantém a nota e avaliado_em."""
        self.editar_album(self.com_nota, genero="Rock")

        self.assertEqual(self.com_nota.genero, "Rock")
        self.assertEqual(self.com_nota.nota, 7)
        self.assertEqual(self.com_nota.avaliado_em, self.ANTES)

    def test_remover_a_nota_limpa_a_hora(self):
        """Trocar a nota por null volta avaliado_em a null."""
        self.editar_album(self.com_nota, nota=None)

        self.assertIsNone(self.com_nota.nota)
        self.assertIsNone(self.com_nota.avaliado_em)


class FiltroArtistaAlbumTests(APITestCase):
    """T17: filtro ?artista=<id> na lista de álbuns."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.yes = Artista.objects.create(nome="Yes")
        self.sem_albuns = Artista.objects.create(nome="Genesis")
        Album.objects.create(titulo="2112", artista=self.rush)
        Album.objects.create(titulo="Signals", artista=self.rush)
        Album.objects.create(titulo="Fragile", artista=self.yes)

    def test_filtra_pelo_artista(self):
        """?artista=<id> devolve só os álbuns desse artista."""
        resposta = self.client.get(self.url, {"artista": self.rush.pk})

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        titulos = [album["titulo"] for album in resposta.data["results"]]
        self.assertEqual(titulos, ["2112", "Signals"])

    def test_artista_sem_albuns_devolve_lista_vazia(self):
        """Um artista que existe, mas não tem álbuns, responde 200 sem resultados."""
        resposta = self.client.get(self.url, {"artista": self.sem_albuns.pk})

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 0)
        self.assertEqual(resposta.data["results"], [])

    def test_artista_invalido_retorna_400(self):
        """Id inexistente ou que não é número responde 400 na chave artista."""
        # Genesis foi o último artista criado, então o id seguinte não existe.
        for artista in [self.sem_albuns.pk + 1, "abc"]:
            with self.subTest(artista=artista):
                resposta = self.client.get(self.url, {"artista": artista})

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(set(resposta.data), {"artista"})


class FiltroSemNotaAlbumTests(APITestCase):
    """T18: filtro ?sem_nota= na lista de álbuns ("quero ouvir")."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        rush = Artista.objects.create(nome="Rush")
        Album.objects.create(titulo="2112", artista=rush, nota=9)
        Album.objects.create(titulo="Presto", artista=rush, nota=0)
        Album.objects.create(titulo="Signals", artista=rush)

    def listar_titulos(self, **parametros) -> list[str]:
        """Lista os álbuns com os parâmetros dados e devolve os títulos."""
        resposta = self.client.get(self.url, parametros)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        return [album["titulo"] for album in resposta.data["results"]]

    def test_true_devolve_so_albuns_sem_nota(self):
        """?sem_nota=true devolve só os álbuns sem nota; a nota 0 fica de fora."""
        self.assertEqual(self.listar_titulos(sem_nota="true"), ["Signals"])

    def test_false_devolve_so_albuns_com_nota(self):
        """?sem_nota=false devolve só os álbuns com nota, inclusive a nota 0."""
        self.assertEqual(self.listar_titulos(sem_nota="false"), ["2112", "Presto"])

    def test_sem_o_parametro_devolve_todos(self):
        """Sem o parâmetro, a lista traz álbuns com e sem nota."""
        self.assertEqual(self.listar_titulos(), ["2112", "Presto", "Signals"])

    def test_valor_invalido_retorna_400(self):
        """Valor diferente de true e false responde 400 na chave sem_nota."""
        resposta = self.client.get(self.url, {"sem_nota": "talvez"})

        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(set(resposta.data), {"sem_nota"})


class FiltroGeneroAlbumTests(APITestCase):
    """T19: filtro ?genero= na lista de álbuns."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        artista = Artista.objects.create(nome="Vários")
        Album.objects.create(titulo="2112", artista=artista, genero="Rock")
        Album.objects.create(titulo="Fragile", artista=artista, genero="ROCK")
        Album.objects.create(titulo="Is This It", artista=artista, genero="Indie Rock")
        Album.objects.create(titulo="Sem genero", artista=artista)

    def test_filtra_pelo_genero_sem_diferenciar_caixa(self):
        """?genero=rock encontra "Rock" e "ROCK", mas não "Indie Rock"."""
        for genero in ["rock", "Rock", "ROCK"]:
            with self.subTest(genero=genero):
                resposta = self.client.get(self.url, {"genero": genero})

                self.assertEqual(resposta.status_code, status.HTTP_200_OK)
                titulos = [album["titulo"] for album in resposta.data["results"]]
                self.assertEqual(titulos, ["2112", "Fragile"])

    def test_genero_sem_albuns_devolve_lista_vazia(self):
        """Um gênero que nenhum álbum tem responde 200 sem resultados."""
        resposta = self.client.get(self.url, {"genero": "jazz"})

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 0)
        self.assertEqual(resposta.data["results"], [])


class OrdenacaoAlbumTests(APITestCase):
    """T20: ordenação da lista de álbuns com ?ordering=."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        rush = Artista.objects.create(nome="Rush")
        # Cada campo leva a uma ordem diferente, e nenhuma é a de criação.
        # A nota 10 também distingue a ordem numérica da alfabética.
        for titulo, ano, nota, genero in [
            ("Moving Pictures", 1981, 10, "B"),
            ("Signals", 1982, None, "A"),
            ("Hemispheres", 1978, 9, "D"),
            ("Presto", 1989, 0, "C"),
        ]:
            Album.objects.create(
                titulo=titulo,
                artista=rush,
                ano_lancamento=ano,
                nota=nota,
                genero=genero,
            )

    def listar(self, ordering: str, campo: str) -> list:
        """Lista os álbuns na ordem pedida e devolve os valores de um campo."""
        resposta = self.client.get(self.url, {"ordering": ordering})
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        return [album[campo] for album in resposta.data["results"]]

    def test_ordena_pelos_campos_permitidos(self):
        """nota, ano_lancamento e titulo ordenam nos dois sentidos."""
        titulos = ["Hemispheres", "Moving Pictures", "Presto", "Signals"]
        casos = [
            ("nota", [None, 0, 9, 10]),
            ("ano_lancamento", [1978, 1981, 1982, 1989]),
            ("titulo", titulos),
        ]

        for campo, crescente in casos:
            with self.subTest(ordering=campo):
                self.assertEqual(self.listar(campo, campo), crescente)
            with self.subTest(ordering=f"-{campo}"):
                self.assertEqual(self.listar(f"-{campo}", campo), crescente[::-1])

    def test_nota_decrescente_deixa_sem_nota_no_fim(self):
        """Em ?ordering=-nota, o álbum sem nota vem depois até da nota 0."""
        self.assertEqual(self.listar("-nota", "nota"), [10, 9, 0, None])

    def test_campo_nao_permitido_usa_a_ordem_padrao(self):
        """?ordering=genero é ignorado e vale a ordem por título."""
        for ordering in ["genero", "-genero"]:
            with self.subTest(ordering=ordering):
                self.assertEqual(
                    self.listar(ordering, "titulo"),
                    ["Hemispheres", "Moving Pictures", "Presto", "Signals"],
                )

    def test_titulo_ordena_sem_diferenciar_caixa(self):
        """?ordering=titulo e -titulo ignoram a caixa, como a ordem padrão."""
        # Com order_by("titulo"), "abacab" iria para o fim, depois de "Signals".
        Album.objects.create(
            titulo="abacab", artista=Artista.objects.create(nome="Genesis")
        )
        titulos = ["abacab", "Hemispheres", "Moving Pictures", "Presto", "Signals"]

        self.assertEqual(self.listar("titulo", "titulo"), titulos)
        self.assertEqual(self.listar("-titulo", "titulo"), titulos[::-1])

    def test_empate_sai_por_titulo(self):
        """Álbuns com a mesma nota e o mesmo ano saem por título, sem caixa."""
        Album.objects.all().delete()
        genesis = Artista.objects.create(nome="Genesis")
        for titulo in ["Trespass", "abacab", "Duke"]:
            Album.objects.create(
                titulo=titulo, artista=genesis, ano_lancamento=1980, nota=8
            )

        for ordering in ["nota", "-nota", "ano_lancamento", "-ano_lancamento"]:
            with self.subTest(ordering=ordering):
                self.assertEqual(
                    self.listar(ordering, "titulo"), ["abacab", "Duke", "Trespass"]
                )

    def test_titulos_iguais_saem_pelo_id(self):
        """Com títulos iguais, a ordem é a do id, com ou sem ?ordering=."""
        Album.objects.all().delete()
        primeiro = Artista.objects.create(nome="ABBA")
        segundo = Artista.objects.create(nome="Queen")
        # O artista de id maior vem antes: assim, a ordem por id do álbum é
        # diferente da ordem por artista, que o índice do banco poderia dar.
        ids = [
            Album.objects.create(titulo="Greatest Hits", artista=artista, nota=8).pk
            for artista in [segundo, primeiro]
        ]

        for ordering in ["", "titulo", "-titulo", "-nota"]:
            with self.subTest(ordering=ordering):
                self.assertEqual(self.listar(ordering, "id"), ids)


class FiltrosCombinadosAlbumTests(APITestCase):
    """T21: filtros e ordenação juntos na lista de álbuns, com paginação."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.yes = Artista.objects.create(nome="Yes")
        # Cada álbum fica de fora de pelo menos um filtro, menos os esperados.
        for titulo, artista, genero, nota in [
            ("2112", self.rush, "Rock", 9),
            ("Presto", self.rush, "rock", 6),
            ("Signals", self.rush, "Rock", None),
            ("Vapor Trails", self.rush, "Rock", None),
            ("Hold Your Fire", self.rush, "Pop", 10),
            ("Fragile", self.yes, "ROCK", 8),
            ("Drama", self.yes, "Rock", None),
            ("90125", self.yes, "Pop", None),
        ]:
            Album.objects.create(
                titulo=titulo, artista=artista, genero=genero, nota=nota
            )

    def listar(self, parametros: dict) -> dict:
        """Lista os álbuns com os parâmetros dados e devolve o corpo da resposta."""
        resposta = self.client.get(self.url, parametros)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        return resposta.data

    def test_rock_com_nota_da_maior_para_a_menor(self):
        """?sem_nota=false&genero=rock&ordering=-nota: só rock com nota, maior antes."""
        dados = self.listar(
            {"sem_nota": "false", "genero": "rock", "ordering": "-nota"}
        )

        notas = [(album["titulo"], album["nota"]) for album in dados["results"]]
        self.assertEqual(notas, [("2112", 9), ("Fragile", 8), ("Presto", 6)])
        self.assertEqual(dados["count"], 3)

    def test_sem_nota_de_um_artista(self):
        """?artista=<id>&sem_nota=true: só os álbuns sem nota desse artista."""
        dados = self.listar({"artista": self.rush.pk, "sem_nota": "true"})

        titulos = [album["titulo"] for album in dados["results"]]
        self.assertEqual(titulos, ["Signals", "Vapor Trails"])
        self.assertEqual(dados["count"], 2)

    def test_paginacao_conta_so_os_filtrados(self):
        """count reflete o filtro, e o link next mantém filtros e ordenação."""
        # 25 álbuns a mais que passam no filtro: 28 no total, mais de uma página.
        for numero in range(1, 26):
            Album.objects.create(
                titulo=f"Ao vivo {numero:02d}",
                artista=self.yes,
                genero="Rock",
                nota=numero % 11,
            )
        parametros = {"sem_nota": "false", "genero": "rock", "ordering": "-nota"}

        primeira = self.listar(parametros)
        segunda = self.client.get(primeira["next"]).data

        self.assertEqual(primeira["count"], 28)
        self.assertEqual(len(primeira["results"]), 20)
        self.assertEqual(len(segunda["results"]), 8)
        self.assertIsNone(segunda["next"])
        # As duas páginas juntas seguem a ordem pedida, sem repetir álbuns.
        albuns = primeira["results"] + segunda["results"]
        notas = [album["nota"] for album in albuns]
        self.assertEqual(notas, sorted(notas, reverse=True))
        self.assertEqual(len({album["id"] for album in albuns}), 28)


class TituloUnicoAlbumTests(APITestCase):
    """T13: título único por artista e ano de lançamento, sem diferenciar caixa."""

    ERRO_COM_ANO = {
        "titulo": ["Este artista já tem um álbum com esse título e ano de lançamento."]
    }
    ERRO_SEM_ANO = {
        "titulo": [
            "Este artista já tem um álbum com esse título sem ano de lançamento."
        ]
    }

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.peter = Artista.objects.create(nome="Peter Gabriel")
        self.outro = Artista.objects.create(nome="Cheap Trick")
        self.album = Album.objects.create(
            titulo="Peter Gabriel", artista=self.peter, ano_lancamento=1977
        )
        self.url_detalhe = reverse("album-detail", args=[self.album.pk])

    def criar_album(self, **campos):
        dados = {"titulo": "Peter Gabriel", "artista": self.peter.pk, **campos}
        return self.client.post(self.url, dados, format="json")

    def editar_album(self, **campos):
        return self.client.patch(self.url_detalhe, campos, format="json")

    def test_mesmo_titulo_e_ano_retorna_400(self):
        """Título e ano repetidos no mesmo artista, com qualquer caixa, dão 400."""
        for titulo in ["Peter Gabriel", "peter gabriel", "PETER GABRIEL"]:
            with self.subTest(titulo=titulo):
                resposta = self.criar_album(titulo=titulo, ano_lancamento=1977)

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(resposta.data, self.ERRO_COM_ANO)
        self.assertEqual(Album.objects.count(), 1)

    def test_mesmo_titulo_em_outros_anos_retorna_201(self):
        """O artista pode ter vários álbuns com o mesmo título em anos diferentes."""
        for ano in [1978, 1980, 1982]:
            with self.subTest(ano=ano):
                resposta = self.criar_album(ano_lancamento=ano)

                self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)

    def test_so_um_album_sem_ano_por_titulo(self):
        """Sem ano conta como um valor: o primeiro é aceito, o segundo dá 400."""
        primeiro = self.criar_album()

        self.assertEqual(primeiro.status_code, status.HTTP_201_CREATED)
        for campos in [{}, {"ano_lancamento": None}]:
            with self.subTest(campos=campos):
                resposta = self.criar_album(titulo="peter gabriel", **campos)

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(resposta.data, self.ERRO_SEM_ANO)

    def test_mesmo_titulo_e_ano_com_outro_artista_retorna_201(self):
        """Outro artista pode ter um álbum com o mesmo título e ano."""
        resposta = self.criar_album(artista=self.outro.pk, ano_lancamento=1977)

        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)

    def test_editar_sem_mudar_titulo_retorna_200(self):
        """Na edição, o álbum não conflita com ele mesmo."""
        dados = {
            "titulo": "Peter Gabriel",
            "artista": self.peter.pk,
            "ano_lancamento": 1977,
            "genero": "Rock",
        }

        put = self.client.put(self.url_detalhe, dados, format="json")
        patch_genero = self.editar_album(genero="Art rock")

        self.assertEqual(put.status_code, status.HTTP_200_OK)
        self.assertEqual(patch_genero.status_code, status.HTTP_200_OK)

    def test_editar_so_um_campo_gerando_conflito_retorna_400(self):
        """PATCH só do título, do artista ou do ano também é validado."""
        Album.objects.create(titulo="So", artista=self.peter, ano_lancamento=1977)
        Album.objects.create(
            titulo="Peter Gabriel", artista=self.outro, ano_lancamento=1977
        )
        Album.objects.create(
            titulo="Peter Gabriel", artista=self.peter, ano_lancamento=1978
        )
        Album.objects.create(titulo="Peter Gabriel", artista=self.peter)
        casos = [
            ({"titulo": "so"}, self.ERRO_COM_ANO),
            ({"artista": self.outro.pk}, self.ERRO_COM_ANO),
            ({"ano_lancamento": 1978}, self.ERRO_COM_ANO),
            ({"ano_lancamento": None}, self.ERRO_SEM_ANO),
        ]

        for campos, erro in casos:
            with self.subTest(campos=campos):
                resposta = self.editar_album(**campos)

                self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
                self.assertEqual(resposta.data, erro)
        self.album.refresh_from_db()
        self.assertEqual(self.album.titulo, "Peter Gabriel")
        self.assertEqual(self.album.artista, self.peter)
        self.assertEqual(self.album.ano_lancamento, 1977)


class AlbunsDoArtistaTests(APITestCase):
    """Testa GET /api/artistas/<id>/albuns/."""

    def setUp(self) -> None:
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.rush = Artista.objects.create(nome="Rush")
        self.outro = Artista.objects.create(nome="Yes")
        Album.objects.create(titulo="Moving Pictures", artista=self.rush)
        Album.objects.create(titulo="2112", artista=self.rush)
        Album.objects.create(titulo="hemispheres", artista=self.rush)
        Album.objects.create(titulo="Fragile", artista=self.outro)
        self.url = reverse("artista-albuns", args=[self.rush.pk])

    def test_devolve_so_os_albuns_do_artista_ordenados_por_titulo(self):
        """A lista tem só os álbuns do artista, por título sem diferenciar caixa."""
        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 3)
        titulos = [album["titulo"] for album in resposta.data["results"]]
        self.assertEqual(titulos, ["2112", "hemispheres", "Moving Pictures"])
        artistas = {album["artista"] for album in resposta.data["results"]}
        self.assertEqual(artistas, {self.rush.pk})

    def test_lista_e_paginada(self):
        """Com mais de 20 álbuns, a resposta traz 20 e o link da próxima página."""
        for numero in range(18):
            Album.objects.create(titulo=f"Ao vivo {numero:02}", artista=self.rush)

        primeira = self.client.get(self.url)
        segunda = self.client.get(primeira.data["next"])

        self.assertEqual(primeira.data["count"], 21)
        self.assertEqual(len(primeira.data["results"]), 20)
        self.assertIsNone(primeira.data["previous"])
        self.assertEqual(len(segunda.data["results"]), 1)
        self.assertIsNone(segunda.data["next"])

    def test_artista_sem_albuns_retorna_lista_vazia(self):
        """Artista sem álbuns → 200 com a lista vazia."""
        sem_albuns = Artista.objects.create(nome="Camel")

        resposta = self.client.get(reverse("artista-albuns", args=[sem_albuns.pk]))

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        self.assertEqual(resposta.data["count"], 0)
        self.assertEqual(resposta.data["results"], [])

    def test_artista_inexistente_retorna_404(self):
        """Id de artista que não existe → 404."""
        inexistente = self.outro.pk + 1

        resposta = self.client.get(reverse("artista-albuns", args=[inexistente]))

        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)

    def test_sem_token_retorna_401(self):
        """Sem o header Authorization → 401."""
        self.client.credentials()

        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, status.HTTP_401_UNAUTHORIZED)


class BuscaAlbumTests(APITestCase):
    """T33: ?search= na lista de álbuns, por título e nome do artista."""

    def setUp(self) -> None:
        self.url = reverse("album-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        self.radiohead = Artista.objects.create(nome="Radiohead")
        self.yes = Artista.objects.create(nome="Yes")
        # Cada álbum fica de fora de pelo menos um filtro, menos os esperados.
        for titulo, artista, genero, nota in [
            ("OK Computer", self.radiohead, "Rock", 10),
            ("In Rainbows", self.radiohead, "Rock", 9),
            ("Kid A", self.radiohead, "Rock", None),
            ("Amnesiac", self.radiohead, "Experimental", 8),
            ("Fragile", self.yes, "ROCK", 8),
            ("Drama", self.yes, "Rock", None),
            ("90125", self.yes, "Pop", None),
        ]:
            Album.objects.create(
                titulo=titulo, artista=artista, genero=genero, nota=nota
            )

    def listar(self, parametros: dict) -> dict:
        """Lista os álbuns com os parâmetros dados e devolve o corpo da resposta."""
        resposta = self.client.get(self.url, parametros)
        self.assertEqual(resposta.status_code, status.HTTP_200_OK)
        return resposta.data

    def listar_titulos(self, **parametros) -> list[str]:
        """Lista os álbuns com os parâmetros dados e devolve os títulos."""
        return [album["titulo"] for album in self.listar(parametros)["results"]]

    def test_buscar_computer_acha_ok_computer(self):
        """?search=computer encontra o álbum por parte do título, sem ver a caixa."""
        titulos = self.listar_titulos(search="computer")

        self.assertEqual(titulos, ["OK Computer"])

    def test_buscar_radiohead_acha_os_albuns_da_banda(self):
        """?search=radiohead encontra os álbuns pelo nome do artista."""
        titulos = self.listar_titulos(search="radiohead")

        self.assertEqual(titulos, ["Amnesiac", "In Rainbows", "Kid A", "OK Computer"])

    def test_paginacao_conta_so_os_filtrados(self):
        """?search= funciona junto com filtros, ordenação e paginação."""
        for numero in range(1, 26):
            Album.objects.create(
                titulo=f"Ao vivo {numero:02d}",
                artista=self.radiohead,
                genero="Rock",
                nota=numero % 11,
            )
        parametros = {
            "search": "radio",
            "sem_nota": "false",
            "genero": "rock",
            "ordering": "-nota",
        }

        primeira = self.listar(parametros)
        segunda = self.client.get(primeira["next"]).data

        self.assertEqual(primeira["count"], 27)
        self.assertEqual(len(primeira["results"]), 20)
        self.assertEqual(len(segunda["results"]), 7)
        self.assertIsNone(segunda["next"])

        albuns = primeira["results"] + segunda["results"]
        notas = [album["nota"] for album in albuns]

        self.assertEqual(notas, sorted(notas, reverse=True))
        self.assertEqual(len({album["id"] for album in albuns}), 27)


class BuscaArtistaTests(APITestCase):
    """T33: ?search= na lista de artistas, por nome."""

    def setUp(self) -> None:
        self.url = reverse("artista-list")
        user = User.objects.create_user(
            username="teste", password=secrets.token_urlsafe(12)
        )
        token = Token.objects.create(user=user)
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token.key}")
        Artista.objects.create(nome="Radiohead")
        Artista.objects.create(nome="Yes")

    def test_buscar_radio_acha_radiohead(self):
        """?search=radio encontra o artista por parte do nome."""
        resposta = self.client.get(self.url, {"search": "radio"})

        self.assertEqual(resposta.status_code, status.HTTP_200_OK)

        artistas = [artista["nome"] for artista in resposta.data["results"]]

        self.assertEqual(artistas, ["Radiohead"])
