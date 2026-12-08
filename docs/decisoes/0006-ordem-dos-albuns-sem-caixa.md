# ADR 0006 – Ordem dos álbuns sem diferenciar caixa

- **Status:** Aceito
- **Data:** 2026-12-05 (revisada em 2026-12-08)
- **Tarefas:** T09, T20 · **Requisitos:** RF04, RF06, RF14

## Contexto

A T09 do BACKLOG definia `Meta.ordering = ["titulo"]` para `Album`, enquanto "Decisões tomadas → Ordem padrão" já dizia que os álbuns seriam ordenados por título sem diferenciar maiúsculas. A ADR 0005 resolveu isso só para os artistas e deixou a pergunta em aberto para os álbuns.

Com `["titulo"]`, o SQLite ordena pelo código dos caracteres: "Yes Album" vem antes de "abbey road". A unicidade do título por artista já ignora a caixa (`UniqueConstraint(Lower("titulo"), "artista")`).

Em 2026-12-05 ficou decidido seguir o mesmo caminho dos artistas.

## Decisão

A ordem padrão dos álbuns é por `Lower("titulo")`, ignorando maiúsculas e minúsculas.

**Revisão de 2026-12-08 (T20):** `?ordering=titulo` também ignora a caixa, e toda ordenação de álbuns termina com um desempate por `Lower("titulo")` e `pk`. Sem um desempate único, o banco não garante a ordem dos empatados, e um álbum poderia se repetir ou sumir entre páginas.

## Alternativas consideradas

- **Manter `["titulo"]`**, como estava na T09: mais simples, mas títulos em minúscula vão para o fim da lista e a ordem fica diferente da dos artistas.

## Consequências

- O BACKLOG (T09) cita `Lower("titulo")`; a migração `0003_album` já nasce com essa ordem.
- O teste de ordem da lista de álbuns (T10, "ordenada por título") deve incluir um título em minúscula para distinguir as duas ordens, como em `test_lista_ordenada_por_nome`.
- `Meta.ordering = [Lower("titulo"), "pk"]` (migração `0006_alter_album_options`, que só muda as opções do `Meta`).
- O `AlbumViewSet` usa o `AlbumOrderingFilter` (`biblioteca/filters.py`) no lugar do `OrderingFilter` global. A limitação da ADR 0005, antes aceita também aqui, passa a valer só para `?ordering=nome` nos artistas.
