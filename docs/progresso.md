# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-08

### Feito
- **T14 – Validar a nota** concluída (PR #21, merge `b921a02`).
  - `41bae90` T14: valida a nota como número inteiro de 0 a 10 — mudança de regra: a nota não aceita mais passos de 0.5 (RF07, ADR 0010, que substitui a 0007); `extra_kwargs` no `AlbumSerializer`, migração `0005_alter_album_nota`, `NotaAlbumTests`.
  - `7976df6` T14: status no BACKLOG aponta o PR #21.
- **T15 – Preencher `avaliado_em`** concluída (PR #22, merge `f80c262`).
  - `a3b7a88` T15: preenche avaliado_em quando a nota muda — `AlbumSerializer.create` e `update`; `AvaliadoEmAlbumTests`.
  - `2a6886b` T15: status no BACKLOG aponta o PR #22.
- **T16 – Recusar a remoção de artista com álbuns** concluída (PR #23, merge `cb17796`).
  - `50f24ce` T16: recusa a remoção de artista com álbuns — `ArtistaViewSet.destroy` responde 409; `ProtecaoArtistaTests`.
  - `ee1d0ec` Formata models.py com o Black.
  - `a96f7bb` progresso com T14 e T15; status da T16 aponta o PR #23.
- **T17 – Filtrar por artista** concluída (PR #24, merge `2f05df3`): `56e6134` `AlbumFilter` com `?artista=<id>`; `a01707a` status.
- **T18 – Lista "quero ouvir"** concluída (PR #25, merge `991079c`): `e6db15e` `?sem_nota=true` ou `false`; `a605e1b` status.
- **T19 – Filtrar por gênero** concluída (PR #26, merge `fcb9ed2`): `b960621` `?genero=` com `iexact`; `100bc19` status.
- **T20 – Ordenar** concluída (PRs #27, merge `abf017d`, e #28, merge `16c9e17`).
  - `fb6c1a4` T20: ordena álbuns por nota, ano e título — `ordering_fields`; `OrdenacaoAlbumTests`.
  - `86c0d0e` T20: status no BACKLOG aponta o PR #27.
  - `05da7de` T20: desempata a ordenação dos álbuns e ignora a caixa do título — correções do `/code-review`: `AlbumOrderingFilter`, `pk` no `Meta.ordering`, migração `0006_alter_album_options` e ADR 0006 revisada.
- Fechamento da sessão: este diário e o BACKLOG (sem commit).

### Anteriores
- **2026-12-07** – `bbdcf19` docstrings nos testes e progresso (PR #16, merge `77a4b03`). T11: `bb33249` testes dos campos obrigatórios e `384573c` status (PR #17, merge `2a33118`). T12: `0f95a97` valida o ano de lançamento e `38f4068` status (PR #18, merge `6a79865`). T13: `a45e4d8` título único por artista e ano e `3a71139` status (PR #19, merge `11290ed`); ADR 0008. `33e46c2` progresso e ADR 0009 e `bfa97b8` progresso aponta o PR (PR #20, merge `e4b8130`).
- **2026-12-05** – T07: `053b385` valida o nome do artista e `8cb7c58` status (PR #11, merge `3021cb4`); `3f2b204` progresso e CHANGELOG (PR #12, merge `d3ea8da`). T08: `56adc25` testes de autenticação e `a75df06` status (PR #13, merge `af51052`). T09: `447502b` model `Album` e `2690ee3` status (PR #14, merge `4b672c2`); ADR 0006. T10: `073f2b2` CRUD de `/api/albuns/` e `66fddfc` status (PR #15, merge `6c17620`); ADR 0007.
- **2026-12-04** – `36385e9` progresso, status e CHANGELOG da T06 (PR #9, merge `92ef54e`); `d450cbe` testes separados no pacote `biblioteca/tests/` (PR #10, merge `4eede22`).
- **2026-12-03** – T05: `1bf7145` model `Artista` (PR #7, merge `8b2db37`). T06: `64d4605` CRUD de `/api/artistas/` (PR #8, merge `44b4dc3`); ADRs 0004 (Black) e 0005 (ordem sem caixa).
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- PRs até o #28 mergeados; `origin/main` em `16c9e17`. A `main` local ainda está em `b921a02` (falta `git pull`), e a branch atual é a `t20-ordenacao`, já mergeada.
- `python manage.py test`: 90 testes, OK (rodado no fechamento). Migrações aplicadas até a `0006` no banco local, nenhuma pendente.
- E0 a E4 concluídas; na E5 (consulta), faltam a T21 e a T22.
- `avaliado_em` só é preenchido pela API: mudar a nota direto no ORM não atualiza o campo.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).

### Próximos passos
1. Atualizar a `main` local e commitar este fechamento.
2. **T21 – Combinar filtros e ordenação**: branch `t21-combina-filtros`; CA: `?sem_nota=false&genero=rock&ordering=-nota` devolve só os álbuns de rock com nota, da maior para a menor; `?artista=<id>&sem_nota=true` devolve só os álbuns sem nota desse artista; o `count` da paginação reflete o filtro. Deve precisar só de testes.
3. Depois: T22 (`GET /api/artistas/<id>/albuns/`), que fecha a E5.
4. Opcional: apagar as branches locais já mergeadas (`t14-validar-nota` a `t20-ordenacao`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
