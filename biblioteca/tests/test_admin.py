import secrets
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone as tz

from biblioteca.models import Album, Artista


class AdminTests(TestCase):
    """T25: Artista e Album no admin do Django, com um superusuário logado."""

    def setUp(self) -> None:
        superusuario = User.objects.create_superuser(
            username="admin", password=secrets.token_urlsafe(16)
        )
        self.client.force_login(superusuario)
        self.artista = Artista.objects.create(nome="Radiohead")
        self.album = Album.objects.create(titulo="OK Computer", artista=self.artista)
        Album.objects.create(titulo="The Bends", artista=self.artista)
        Album.objects.create(titulo="In Rainbows", artista=self.artista)
        Album.objects.create(
            titulo="Pablo Honey", artista=self.artista, ano_lancamento=1993
        )

    def test_lista_e_adicao_respondem_200(self):
        """A lista e a tela de adição dos dois models respondem 200."""
        for nome_url in [
            "admin:biblioteca_artista_changelist",
            "admin:biblioteca_artista_add",
            "admin:biblioteca_album_changelist",
            "admin:biblioteca_album_add",
        ]:
            with self.subTest(nome_url=nome_url):
                resposta = self.client.get(reverse(nome_url))
                self.assertEqual(resposta.status_code, 200)

    def test_busca_de_album_pelo_nome_do_artista(self):
        """A busca da lista de álbuns encontra pelo nome do artista."""
        resposta = self.client.get(
            reverse("admin:biblioteca_album_changelist"), {"q": "radiohead"}
        )
        self.assertContains(resposta, "OK Computer")

    def test_avaliado_em_e_somente_leitura(self):
        """avaliado_em aparece na edição, mas não é um campo do formulário."""
        resposta = self.client.get(
            reverse("admin:biblioteca_album_change", args=[self.album.pk])
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertNotIn("avaliado_em", resposta.context["adminform"].form.fields)
        self.assertContains(resposta, "field-avaliado_em")

    def test_nome_duplicado_com_outra_caixa_mostra_erro(self):
        """Nome de artista repetido com outra caixa dá erro no formulário."""
        resposta = self.client.post(
            reverse("admin:biblioteca_artista_add"), {"nome": "RADIOHEAD"}
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Já existe um artista com esse nome.")
        self.assertEqual(Artista.objects.count(), 1)

    def test_apagar_artista_com_albuns_e_bloqueado(self):
        """Apagar um artista com álbuns pelo admin não remove nada do banco."""
        resposta = self.client.post(
            reverse("admin:biblioteca_artista_delete", args=[self.artista.pk]),
            {"post": "yes"},
        )
        # Em vez de apagar, o admin volta à confirmação listando os protegidos.
        self.assertEqual(resposta.status_code, 200)
        self.assertTrue(resposta.context["protected"])
        self.assertTrue(Artista.objects.filter(pk=self.artista.pk).exists())
        self.assertTrue(Album.objects.filter(pk=self.album.pk).exists())

    def test_nota_11_no_formulario_mostra_erro_no_campo_nota(self):
        """T26: nota 11 no formulário de álbum dá erro no campo nota."""
        resposta = self.client.post(
            reverse("admin:biblioteca_album_add"),
            {"titulo": "Kid A", "artista": self.artista.pk, "nota": 11},
        )
        # Formulário inválido: o admin devolve a página com o erro, sem salvar.
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.context["adminform"].form.errors["nota"],
            ["A nota deve ser um número inteiro de 0 a 10."],
        )
        self.assertFalse(Album.objects.filter(titulo="Kid A").exists())

    def test_ano_invalido_mostra_erro_no_campo_ano_lancamento(self):
        """T26: 1899 e o ano que vem dão erro no campo ano_lancamento."""
        ano_atual = tz.localdate().year

        for ano in [1899, (ano_atual + 1)]:
            with self.subTest(ano=ano):
                resposta = self.client.post(
                    reverse("admin:biblioteca_album_add"),
                    {
                        "titulo": "Novo álbum",
                        "artista": self.artista.pk,
                        "ano_lancamento": ano,
                    },
                )

                self.assertEqual(resposta.status_code, 200)
                self.assertEqual(
                    resposta.context["adminform"].form.errors["ano_lancamento"],
                    [f"O ano de lançamento deve estar entre 1900 e {ano_atual}."],
                )
                self.assertFalse(Album.objects.filter(titulo="Novo álbum").exists())

    def test_album_duplicado_mostra_erro_de_duplicacao(self):
        """T13: título e ano repetidos, com outra caixa, dão erro no formulário."""
        resposta = self.client.post(
            reverse("admin:biblioteca_album_add"),
            {
                "titulo": "pABLo honey",
                "artista": self.artista.pk,
                "ano_lancamento": 1993,
            },
        )

        quantidade = Album.objects.filter(
            titulo__iexact="Pablo Honey",
            artista=self.artista,
            ano_lancamento=1993,
        ).count()

        self.assertEqual(quantidade, 1)
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(
            resposta.context["adminform"].form.errors["__all__"],
            ["Este artista já tem um álbum com esse título e ano de lançamento."],
        )


class AvaliadoEmAdminTests(TestCase):
    """T27: salvar um álbum pelo admin preenche avaliado_em como na API."""

    # No passado: a sessão do login, criada com a hora real, continua válida.
    AGORA = datetime(2026, 1, 10, 12, 0, tzinfo=timezone.utc)
    ANTES = AGORA - timedelta(days=30)

    def setUp(self) -> None:
        superusuario = User.objects.create_superuser(
            username="admin", password=secrets.token_urlsafe(16)
        )
        self.client.force_login(superusuario)
        self.rush = Artista.objects.create(nome="Rush")
        self.sem_nota = Album.objects.create(titulo="Signals", artista=self.rush)
        self.com_nota = Album.objects.create(
            titulo="2112", artista=self.rush, nota=7, avaliado_em=self.ANTES
        )

    def criar(self, nota: int | str) -> Album:
        """Cria um álbum pelo formulário do admin, com a hora fixada em AGORA."""
        titulo = f"Álbum com nota {nota!r}"
        with patch("django.utils.timezone.now", return_value=self.AGORA):
            resposta = self.client.post(
                reverse("admin:biblioteca_album_add"),
                {"titulo": titulo, "artista": self.rush.pk, "nota": nota},
            )
        # Salvar com sucesso redireciona para a lista; com erro, seria 200.
        self.assertRedirects(resposta, reverse("admin:biblioteca_album_changelist"))
        return Album.objects.get(titulo=titulo)

    def editar(self, album: Album, **campos: int | str) -> None:
        """Envia o formulário de edição completo, trocando só os campos dados."""
        dados = {
            "titulo": album.titulo,
            "artista": album.artista.pk,
            "nota": "" if album.nota is None else album.nota,
            **campos,
        }
        with patch("django.utils.timezone.now", return_value=self.AGORA):
            resposta = self.client.post(
                reverse("admin:biblioteca_album_change", args=[album.pk]), dados
            )
        self.assertRedirects(resposta, reverse("admin:biblioteca_album_changelist"))
        album.refresh_from_db()

    def test_criar_com_nota_preenche_avaliado_em(self):
        """Criar com nota preenche avaliado_em; a nota 0 também conta."""
        for nota in [0, 7]:
            with self.subTest(nota=nota):
                self.assertEqual(self.criar(nota).avaliado_em, self.AGORA)

    def test_criar_sem_nota_deixa_avaliado_em_nulo(self):
        """Criar com a nota em branco deixa avaliado_em nulo."""
        self.assertIsNone(self.criar("").avaliado_em)

    def test_dar_nota_a_album_sem_nota_preenche_avaliado_em(self):
        """Dar nota a um álbum que não tinha preenche avaliado_em."""
        self.editar(self.sem_nota, nota=9)
        self.assertEqual(self.sem_nota.nota, 9)
        self.assertEqual(self.sem_nota.avaliado_em, self.AGORA)

    def test_mudar_nota_atualiza_avaliado_em(self):
        """Trocar 7 por 8 atualiza avaliado_em."""
        self.editar(self.com_nota, nota=8)
        self.assertEqual(self.com_nota.nota, 8)
        self.assertEqual(self.com_nota.avaliado_em, self.AGORA)

    def test_salvar_sem_mudar_nota_mantem_avaliado_em(self):
        """Editar outro campo, com a mesma nota, mantém avaliado_em."""
        self.editar(self.com_nota, genero="Rock")
        self.assertEqual(self.com_nota.genero, "Rock")
        self.assertEqual(self.com_nota.avaliado_em, self.ANTES)

    def test_remover_nota_limpa_avaliado_em(self):
        """Apagar a nota no formulário volta avaliado_em a null."""
        self.editar(self.com_nota, nota="")
        self.assertIsNone(self.com_nota.nota)
        self.assertIsNone(self.com_nota.avaliado_em)
