# ADR 0007 – Nota devolvida como texto no JSON

- **Status:** Substituído pela [ADR 0010](0010-nota-inteira.md)
- **Data:** 2026-12-05
- **Tarefas:** T10, T14, T15, T23 · **Requisitos:** RF07, RF08

## Contexto

`Album.nota` é um `DecimalField(max_digits=3, decimal_places=1)`. Com a configuração padrão do DRF (`COERCE_DECIMAL_TO_STRING = True`), o `AlbumSerializer` criado na T10 devolve a nota como texto: `"nota": "7.5"`, e não `"nota": 7.5`. Nenhum documento registrava esse formato, e ele afeta os testes da T14 e da T15 e os exemplos `curl` da T23.

Em 2026-12-05 ficou decidido manter o padrão.

## Decisão

A API devolve `nota` como texto com uma casa decimal (ex.: `"7.5"`, `"10.0"`) e `null` quando não há nota. Na entrada, a API aceita número (`7.5`) ou texto (`"7.5"`). A configuração global `REST_FRAMEWORK` não muda.

## Alternativas consideradas

- **`COERCE_DECIMAL_TO_STRING = False`**: devolve número no JSON, o que é mais natural para quem consome a API. Mas acrescenta uma chave à configuração global do DRF, que o CLAUDE.md pede para manter enxuta. Além disso, o número passa por `float` no cliente, justamente a perda de precisão que o `Decimal` evita.

## Consequências

- Nos testes, compare a nota da resposta com texto (`"7.5"`) ou converta com `Decimal(resposta.data["nota"])`. Não compare com `float`.
- Os exemplos `curl` do README (T23) mostram a nota entre aspas na resposta.
- A validação do passo de 0.5 (T14) continua sendo feita com `Decimal` no serializer, sem depender do formato de saída.
