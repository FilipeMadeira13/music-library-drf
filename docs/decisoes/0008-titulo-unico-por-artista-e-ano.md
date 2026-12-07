# ADR 0008 – Título único por artista e ano

- **Status:** Aceito
- **Data:** 2026-12-07
- **Tarefas:** T09, T13 · **Requisitos:** RF05, RF06

## Contexto

O RF06 proibia dois álbuns com o mesmo título para o mesmo artista. Mas há artistas com álbuns homônimos: o Cheap Trick tem um "Cheap Trick" de 1977 e outro de 1997, e os quatro primeiros álbuns do Peter Gabriel se chamam "Peter Gabriel" (1977, 1978, 1980 e 1982). A regra impedia cadastrá-los.

O ano de lançamento é opcional (RF05), então a regra também precisa dizer o que vale para álbuns sem ano.

## Decisão

O trio título + artista + ano de lançamento é único, sem diferenciar maiúsculas no título. "Sem ano" conta como um valor: um artista pode ter um álbum sem ano com cada título, mesmo que já tenha outros com ano.

No banco, são duas constraints:

- `UniqueConstraint(Lower("titulo"), "artista", "ano_lancamento")`;
- `UniqueConstraint(Lower("titulo"), "artista", condition=Q(ano_lancamento__isnull=True))`, porque no SQL dois `NULL` não são iguais e a primeira não barra álbuns repetidos sem ano.

## Alternativas consideradas

- **Remover a unicidade**: aceita qualquer caso, mas nada impede cadastrar o mesmo álbum duas vezes por engano.
- **Exigir o ano quando já existe um álbum com o mesmo título**: evita a possível duplicata entre "com ano" e "sem ano", mas complica a regra e não cabe em uma constraint simples.
- **`nulls_distinct=False` em uma única constraint**: o SQLite não aceita.

## Consequências

- A validação fica em `AlbumSerializer.validate`, que enxerga os três campos. No `PATCH`, os campos não enviados vêm da instância. O erro sai na chave `titulo`.
- O mesmo álbum pode ser cadastrado uma vez com ano e outra sem ano.
- Álbuns homônimos do mesmo ano ainda conflitam (ex.: o Teal e o Black Album do Weezer, de 2019). Para cadastrar os dois, diferencie no título: "Weezer (Teal Album)".
