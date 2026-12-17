from datetime import datetime

from django.utils import timezone


def calcular_avaliado_em(
    nota: int | None,
    nota_anterior: int | None = None,
    avaliado_em: datetime | None = None,
) -> datetime | None:
    """Devolve o avaliado_em de um álbum cuja nota passa de nota_anterior a nota.

    Na criação, só a nota é informada: antes dela não havia nota nem data.
    """
    if nota == nota_anterior:
        return avaliado_em
    # Nota 0 é uma avaliação; só None significa "sem nota".
    return None if nota is None else timezone.now()
