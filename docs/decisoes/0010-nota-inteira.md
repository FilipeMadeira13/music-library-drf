# ADR 0010 – Nota inteira de 0 a 10

- **Status:** Aceito (substitui a ADR 0007; validação revista pela ADR 0011)
- **Data:** 2026-12-08
- **Tarefas:** T09, T14, T15, T23, T24 · **Requisitos:** RF07, RF08

## Contexto

O RF07 aceitava notas de 0 a 10 em passos de 0.5, por isso `Album.nota` era um `DecimalField` e saía como texto no JSON (ADR 0007). Em 2026-12-08, antes de a T14 ser implementada, ficou decidido não aceitar mais notas quebradas.

## Decisão

- A nota é um número inteiro de 0 a 10, ou `null` ("quero ouvir").
- `Album.nota` passa a ser `PositiveSmallIntegerField(null=True, blank=True)` (migração `0005_alter_album_nota`).
- A API devolve a nota como número (`7`), não mais como texto (`"7.0"`).
- Todo valor inválido responde 400 com `{"nota": ["A nota deve ser um número inteiro de 0 a 10."]}`. A regra fica em `extra_kwargs` do `AlbumSerializer`.

## Alternativas consideradas

- **Manter o `DecimalField` e só recusar frações**: dispensa a migração, mas o tipo do campo não combina com a regra e a nota continua saindo como texto.
- **`validate_nota` no serializer**: o DRF só chama esse método depois de converter o valor, então `7.5` e `"abc"` cairiam na mensagem padrão do `IntegerField`. Com `error_messages`, a mensagem é a mesma em todos os casos.

## Consequências

- Nos testes, compare a nota com `int`.
- O `IntegerField` do DRF aceita `7.0` e `"7"` e os grava como `7`: o valor é inteiro, só a escrita muda.
- O intervalo é validado só na API, como o ano de lançamento (T12); não há constraint no banco.
- O banco local não tinha álbuns na troca, então nenhuma nota precisou ser convertida.
