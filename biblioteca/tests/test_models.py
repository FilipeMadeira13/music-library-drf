from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase

from biblioteca.models import Album, Artista


class ArtistaModelTests(TestCase):
    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")

    def test_nome_duplicado_levanta_erro_de_integridade(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Artista.objects.create(nome="radiohead")

    def test_string_do_artista_retorna_nome(self):
        self.assertEqual(str(self.artista), "Radiohead")


class AlbumModelTests(TestCase):
    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")
        self.album = Album.objects.create(titulo="OK Computer", artista=self.artista)

    def test_titulo_duplicado_no_mesmo_artista_levanta_erro_de_integridade(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Album.objects.create(titulo="ok computer", artista=self.artista)

    def test_mesmo_titulo_com_outro_artista_e_aceito(self):
        outro = Artista.objects.create(nome="Easy Star All-Stars")

        Album.objects.create(titulo="OK Computer", artista=outro)

        self.assertEqual(Album.objects.filter(titulo__iexact="ok computer").count(), 2)

    def test_apagar_artista_com_albuns_levanta_erro_de_protecao(self):
        with self.assertRaises(ProtectedError):
            self.artista.delete()

        self.assertTrue(Artista.objects.filter(pk=self.artista.pk).exists())

    def test_string_do_album_retorna_titulo(self):
        self.assertEqual(str(self.album), "OK Computer")
