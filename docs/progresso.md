# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-09

### Feito
- **Rotas com `basename` explícito** (PR #29, merge `0b0143d`).
  - `c1e6567` Rotas com basename explícito no router — `basename="artista"` e `"album"` em `biblioteca/urls.py` (os nomes das rotas não mudam); a regra foi para o CLAUDE.md ("Estrutura") e o CHANGELOG ("Não lançado").
  - `561fe81` Docs: progresso da sessão de 2026-12-08 e status da T20.
- **T21 – Combinar filtros e ordenação** concluída (PR #30, merge `ebcd1d4`).
  - `aad3ad4` T21: testa filtros e ordenação combinados — `FiltrosCombinadosAlbumTests`; nenhuma mudança em código de produção.
  - `1ad4be1` T21: status no BACKLOG aponta o PR #30.
- Fechamento da sessão: este diário (sem commit).

### Anteriores
- **2026-12-08** – T14: `41bae90` nota inteira de 0 a 10 e `7976df6` status (PR #21, merge `b921a02`); ADR 0010. T15: `a3b7a88` `avaliado_em` e `2a6886b` status (PR #22, merge `f80c262`). T16: `50f24ce` 409 ao apagar artista com álbuns, `ee1d0ec` Black no models.py e `a96f7bb` progresso (PR #23, merge `cb17796`). T17: `56e6134` e `a01707a` (PR #24, merge `2f05df3`). T18: `e6db15e` e `a605e1b` (PR #25, merge `991079c`). T19: `b960621` e `100bc19` (PR #26, merge `fcb9ed2`). T20: `fb6c1a4` e `86c0d0e` (PR #27, merge `abf017d`); `05da7de` desempate por `pk` e ADR 0006 revisada (PR #28, merge `16c9e17`).
- **2026-12-07** – `bbdcf19` docstrings nos testes e progresso (PR #16, merge `77a4b03`). T11: `bb33249` testes dos campos obrigatórios e `384573c` status (PR #17, merge `2a33118`). T12: `0f95a97` valida o ano de lançamento e `38f4068` status (PR #18, merge `6a79865`). T13: `a45e4d8` título único por artista e ano e `3a71139` status (PR #19, merge `11290ed`); ADR 0008. `33e46c2` progresso e ADR 0009 e `bfa97b8` progresso aponta o PR (PR #20, merge `e4b8130`).
- **2026-12-05** – T07: `053b385` valida o nome do artista e `8cb7c58` status (PR #11, merge `3021cb4`); `3f2b204` progresso e CHANGELOG (PR #12, merge `d3ea8da`). T08: `56adc25` testes de autenticação e `a75df06` status (PR #13, merge `af51052`). T09: `447502b` model `Album` e `2690ee3` status (PR #14, merge `4b672c2`); ADR 0006. T10: `073f2b2` CRUD de `/api/albuns/` e `66fddfc` status (PR #15, merge `6c17620`); ADR 0007.
- **2026-12-04** – `36385e9` progresso, status e CHANGELOG da T06 (PR #9, merge `92ef54e`); `d450cbe` testes separados no pacote `biblioteca/tests/` (PR #10, merge `4eede22`).
- **2026-12-03** – T05: `1bf7145` model `Artista` (PR #7, merge `8b2db37`). T06: `64d4605` CRUD de `/api/artistas/` (PR #8, merge `44b4dc3`); ADRs 0004 (Black) e 0005 (ordem sem caixa).
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- PRs até o #30 mergeados; `origin/main` em `ebcd1d4`. A `main` local está em `0b0143d` (falta `git pull`), e a branch atual é a `t21-combina-filtros`, já mergeada.
- `python manage.py test`: 93 testes, OK (rodado no fechamento). Migrações até a `0006`; a T21 não criou nenhuma.
- E0 a E4 concluídas; na E5 (consulta), falta só a T22.
- `avaliado_em` só é preenchido pela API: mudar a nota direto no ORM não atualiza o campo.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).
- O Black não está instalado no `.venv`: o limite de 88 caracteres da T21 foi conferido à mão.

### Próximos passos
1. Commitar este fechamento e atualizar a `main` local (`git pull`).
2. **T22 – Álbuns de um artista**: branch `t22-albuns-do-artista`; `@action(detail=True)` no `ArtistaViewSet` usando o `AlbumSerializer`. CA: `GET /api/artistas/<id>/albuns/` devolve só os álbuns do artista, paginados e ordenados por título; artista sem álbuns → 200 com lista vazia; inexistente → 404; sem token → 401. Fecha a E5.
3. Depois: E6 (T23 README, T24 roteiro de aceite e cobertura).
4. Opcional: apagar as branches locais já mergeadas (`t14-validar-nota` a `t21-combina-filtros` e `basename-rotas`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
