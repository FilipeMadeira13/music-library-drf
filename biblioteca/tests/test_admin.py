import secrets

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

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
