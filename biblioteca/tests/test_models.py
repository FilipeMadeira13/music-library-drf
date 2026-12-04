from django.db import IntegrityError, transaction
from django.test import TestCase

from biblioteca.models import Artista


class ArtistaModelTests(TestCase):
    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")

    def test_nome_duplicado_levanta_erro_de_integridade(self):
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Artista.objects.create(nome="radiohead")

    def test_string_do_artista_retorna_nome(self):
        self.assertEqual(str(self.artista), "Radiohead")
