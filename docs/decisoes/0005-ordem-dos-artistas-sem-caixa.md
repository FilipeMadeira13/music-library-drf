# ADR 0005 – Ordem dos artistas sem diferenciar caixa

- **Status:** Aceito
- **Data:** 2026-12-03
- **Tarefas:** T05, T06 · **Requisitos:** RF01, RF02

## Contexto

O BACKLOG (T05 e "Decisões tomadas → Ordem padrão") define `Meta.ordering = ["nome"]` para `Artista`, e a migração `0001_initial` foi gerada assim. Durante a T06, o `biblioteca/models.py` passou a usar `ordering = [Lower("nome")]`, sem migração nova (`makemigrations --check` aponta `0002_alter_artista_options`) e sem registro em doc.

Com `["nome"]`, o SQLite ordena pelo código dos caracteres: maiúsculas vêm antes das minúsculas, então "Yes" aparece antes de "beatles". Com `Lower("nome")`, a ordem ignora a caixa, o que combina com a unicidade, que também ignora a caixa (`UniqueConstraint(Lower("nome"))`).

Em 2026-12-03 foi confirmado que a mudança é intencional.

## Decisão

A ordem padrão dos artistas é por `Lower("nome")`, ignorando maiúsculas e minúsculas.

## Alternativas consideradas

- **Manter `["nome"]`**, como está no BACKLOG: mais simples, mas nomes em minúscula vão para o fim da lista.
- **Ordenar com collation `NOCASE`** no campo: resolve no banco, mas depende do SQLite e não se aplica ao `OrderingFilter`.

## Consequências

- Migração `0002_alter_artista_options` (só muda as opções do `Meta`, sem alterar a tabela).
- O BACKLOG (T05 e "Ordem padrão") cita `Lower("nome")`.
- O teste `test_lista_ordenada_por_nome` inclui "beatles" em minúscula, para distinguir as duas ordens.
- **Limitação:** a regra vale só para a ordem padrão. Com `?ordering=nome`, o `OrderingFilter` global troca `Meta.ordering` por um `order_by("nome")` simples, e a caixa volta a contar ("Yes" antes de "beatles"). Fica aceito assim; se incomodar, a view pode ordenar por um campo anotado com `Lower("nome")`.
- A mesma pergunta vale para os álbuns (`Meta.ordering = ["titulo"]` na T09).
