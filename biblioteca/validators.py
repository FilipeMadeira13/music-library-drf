from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils import timezone

ERRO_NOTA = "A nota deve ser um número inteiro de 0 a 10."

# Instâncias de Min/MaxValueValidator, e não uma função: o ModelSerializer
# reconhece esses dois tipos e os converte em min_value/max_value do campo.
VALIDADORES_NOTA = [
    MinValueValidator(0, message=ERRO_NOTA),
    MaxValueValidator(10, message=ERRO_NOTA),
]


def validar_ano_lancamento(valor: int) -> None:
    # Função, e não MaxValueValidator: o limite muda a cada ano e é calculado
    # a cada validação, no fuso local (ADR 0002). O Django e o DRF não chamam
    # validadores com valor vazio, então None ("sem ano") nunca chega aqui.
    ano_atual = timezone.localdate().year
    if not 1900 <= valor <= ano_atual:
        raise ValidationError(
            f"O ano de lançamento deve estar entre 1900 e {ano_atual}."
        )
