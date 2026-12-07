from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase

from biblioteca.models import Album, Artista


class ArtistaModelTests(TestCase):
    """T05: regras do model Artista, direto no ORM."""

    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")

    def test_nome_duplicado_levanta_erro_de_integridade(self):
        """O banco recusa o mesmo nome de artista com outra caixa."""
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Artista.objects.create(nome="radiohead")

    def test_string_do_artista_retorna_nome(self):
        """str(artista) devolve o nome."""
        self.assertEqual(str(self.artista), "Radiohead")


class AlbumModelTests(TestCase):
    """T09: regras do model Album, direto no ORM."""

    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")
        self.album = Album.objects.create(titulo="OK Computer", artista=self.artista)

    def test_titulo_duplicado_sem_ano_levanta_erro_de_integridade(self):
        """O banco recusa dois álbuns sem ano com o mesmo título, com outra caixa."""
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Album.objects.create(titulo="ok computer", artista=self.artista)

    def test_titulo_e_ano_duplicados_levantam_erro_de_integridade(self):
        """T13: o banco recusa o mesmo título, com outra caixa, no mesmo ano."""
        Album.objects.create(titulo="Kid A", artista=self.artista, ano_lancamento=2000)

        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Album.objects.create(
                    titulo="kid a", artista=self.artista, ano_lancamento=2000
                )

    def test_mesmo_titulo_com_anos_diferentes_e_aceito(self):
        """T13: o mesmo artista pode repetir o título em outro ano ou sem ano."""
        for ano in [1997, 2017]:
            Album.objects.create(
                titulo="OK Computer", artista=self.artista, ano_lancamento=ano
            )

        # Os dois acima e o do setUp, que não tem ano.
        self.assertEqual(Album.objects.filter(titulo="OK Computer").count(), 3)

    def test_mesmo_titulo_com_outro_artista_e_aceito(self):
        """Dois artistas diferentes podem ter álbuns com o mesmo título."""
        outro = Artista.objects.create(nome="Easy Star All-Stars")

        Album.objects.create(titulo="OK Computer", artista=outro)

        self.assertEqual(Album.objects.filter(titulo__iexact="ok computer").count(), 2)

    def test_apagar_artista_com_albuns_levanta_erro_de_protecao(self):
        """Apagar um artista com álbuns dá ProtectedError e ele continua no banco."""
        with self.assertRaises(ProtectedError):
            self.artista.delete()

        self.assertTrue(Artista.objects.filter(pk=self.artista.pk).exists())

    def test_string_do_album_retorna_titulo(self):
        """str(album) devolve o título."""
        self.assertEqual(str(self.album), "OK Computer")
