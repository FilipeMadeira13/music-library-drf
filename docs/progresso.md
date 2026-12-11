# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-10

### Feito
- `70a4977` Docs: progresso da sessão de 2026-12-09 (entrou junto com a T22).
- **T22 – Álbuns de um artista** concluída (PR #31, merge `66faa68`).
  - `2e78ab4` T22: lista os álbuns de um artista — `@action(detail=True)` `albuns` no `ArtistaViewSet` (rota `artista-albuns`) e testes `AlbunsDoArtistaTests`. Fecha a E5.
  - `48c9db3` Status no BACKLOG aponta os PRs #30 (T21) e #31 (T22) (PR #32, merge `09a464b`).
- **T23 – README** concluída (PR #33, merge `54eb8f2`).
  - `f418c8a` T23: README com exemplos `curl` da API, conferidos contra o `manage.py testserver`.
  - `53ff2e3` T23: status no BACKLOG aponta o PR #33.
- **Backlog da E7** (PR #34, merge `c93bde6`).
  - `3184857` Backlog: E7 com admin, API navegável e Swagger — tarefas T25 a T31, requisito RNF09 e três decisões novas ("Login no navegador", "Documentação OpenAPI", "Regras no admin"). A T24 passa a depender da E7.
- Esta entrada e a limpeza do "Não lançado" do CHANGELOG foram escritas em 2026-12-11, na branch `docs-progresso-changelog`.

### Anteriores
- **2026-12-09** – Rotas com `basename` explícito: `c1e6567` e `561fe81` progresso (PR #29, merge `0b0143d`). T21: `aad3ad4` filtros e ordenação combinados e `1ad4be1` status (PR #30, merge `ebcd1d4`).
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
- PRs até o #34 mergeados; `main` local e `origin/main` em `c93bde6`. As branches locais já mergeadas foram apagadas.
- `python manage.py test`: 98 testes, OK (rodado em 2026-12-11). Migrações até a `0006`; a T22 e a T23 não criaram nenhuma.
- E0 a E5 concluídas; da E6, a T23 está feita e a T24 ficou para depois da E7.
- `biblioteca/admin.py` ainda não registra nenhum model.
- `avaliado_em` só é preenchido pela API: mudar a nota direto no ORM (ou pelo admin, até a T27) não atualiza o campo.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).
- O Black não está instalado no `.venv` (só na extensão do VS Code, ADR 0004): o limite de 88 caracteres é conferido à mão.

### Próximos passos
1. Commitar esta correção dos docs (branch `docs-progresso-changelog`).
2. **T25 – Registrar `Artista` e `Album` no admin**: branch `t25-admin`. CA: lista e tela de adição dos dois models → 200 com superusuário logado; `avaliado_em` só para leitura; nome duplicado em outra caixa → erro "Já existe um artista com esse nome." no formulário; apagar artista com álbuns é bloqueado; testes com `TestCase` e `client.force_login`.
3. Depois: T26 a T31 (E7) e, por fim, a T24.

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
