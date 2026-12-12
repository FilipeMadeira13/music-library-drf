import datetime
from unittest import mock

from django.core.exceptions import ValidationError
from django.db import IntegrityError, transaction
from django.db.models import ProtectedError
from django.test import TestCase
from django.utils import timezone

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


class AlbumValidadoresTests(TestCase):
    """T26: full_clean() aplica as regras de nota e ano, fora da API."""

    def setUp(self) -> None:
        self.artista = Artista.objects.create(nome="Radiohead")

    def validar(self, **campos) -> None:
        Album(titulo="Kid A", artista=self.artista, **campos).full_clean()

    def test_nota_fora_de_0_a_10_da_erro_na_chave_nota(self):
        """Notas 11 e -1 levantam ValidationError só na chave nota."""
        for nota in [11, -1]:
            with self.subTest(nota=nota):
                with self.assertRaises(ValidationError) as contexto:
                    self.validar(nota=nota)
                self.assertEqual(
                    contexto.exception.message_dict,
                    {"nota": ["A nota deve ser um número inteiro de 0 a 10."]},
                )

    def test_nota_de_0_a_10_ou_vazia_e_aceita(self):
        """Notas 0 e 10, e a nota vazia, passam no full_clean()."""
        for nota in [0, 10, None]:
            with self.subTest(nota=nota):
                self.validar(nota=nota)

    def test_ano_fora_do_intervalo_da_erro_na_chave_ano_lancamento(self):
        """1899 e o ano atual + 1 levantam ValidationError em ano_lancamento."""
        ano_atual = timezone.localdate().year
        mensagem = f"O ano de lançamento deve estar entre 1900 e {ano_atual}."
        for ano in [1899, ano_atual + 1]:
            with self.subTest(ano=ano):
                with self.assertRaises(ValidationError) as contexto:
                    self.validar(ano_lancamento=ano)
                self.assertEqual(
                    contexto.exception.message_dict, {"ano_lancamento": [mensagem]}
                )

    def test_ano_no_intervalo_ou_vazio_e_aceito(self):
        """1900, o ano atual e o ano vazio passam no full_clean()."""
        for ano in [1900, timezone.localdate().year, None]:
            with self.subTest(ano=ano):
                self.validar(ano_lancamento=ano)

    def test_ano_atual_e_calculado_na_hora(self):
        """O limite segue timezone.localdate(): com a data em 2030, 2030 vale."""
        with mock.patch(
            "django.utils.timezone.localdate", return_value=datetime.date(2030, 1, 1)
        ):
            self.validar(ano_lancamento=2030)
            with self.assertRaises(ValidationError):
                self.validar(ano_lancamento=2031)
