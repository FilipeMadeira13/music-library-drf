# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-17

### Feito
- **Docs e épico E8:** `3194199` progresso de 2026-12-12 e correção de inconsistências (PR #46, merge `a26581c`); `15100df` épico E8 no BACKLOG (T32 a T40) e requisitos de produção (entrou pelo PR #47).
- **T27 – `avaliado_em` pelo admin** concluída (PR #47, merge `203ce0e`).
  - `b91236b` T27: preenche `avaliado_em` pelo admin. A regra da T15 vira `calcular_avaliado_em` (`biblioteca/avaliacao.py`), usada pelo serializer e pelo `AlbumAdmin.save_model`.
  - `2168f46` T27: status no BACKLOG.
- **T32 (JWT) em espera:** o `simplejwt` 5.5.1 declara suporte até o Django 5.2, e os testes da branch principal vão até o 6.0. Não foi testado na prática no 6.1.
- **T28 – API navegável com login por sessão** concluída (PR #48, merge `4c383ec`).
  - `5f21d2a` T28: `SessionAuthentication` depois da `TokenAuthentication`, login em `/api-auth/`, testes em `test_sessao.py` e ADR 0012.
  - `1de4609` Docs: a T32 deixa de bloquear a T24 e a T39; os CA da T29 e da T30 passam a citar a `TokenAuthentication`.
  - `b7ab3e8` T28: status no BACKLOG.
- **T29 – Schema OpenAPI** concluída (PR #49, merge `5d820fb`).
  - `78f9861` T29: `drf-spectacular` 0.30.0, schema em `/api/schema/` com autenticação, `extend_schema` para corrigir `/api/artistas/{id}/albuns/`, `sem_nota` e `ordering`, e testes em `test_schema.py`.
  - `082ed1f` T29: status no BACKLOG.
- Esta entrada foi commitada em 2026-12-18, na branch `docs-progresso-t29`, junto com a ADR 0013 (por que usar o `drf-spectacular` no Django 6.1), as linhas dela no CHANGELOG e a sincronização do CLAUDE.md (`/sincronizar-docs`).

### Anteriores
- **2026-12-12** – T26: `94e2ac7` validadores reutilizáveis de nota e ano e `4f72044` status (PR #37, merge `cf5275f`); ADR 0011.
- **2026-12-11** – Escrita em `c390e40` (PR #35, merge `036425a`): progresso de 2026-12-10 e limpeza do CHANGELOG. T25: `8600f4a` `.gitignore` ignora `.vscode/` e `1cd1981` registra `Artista` e `Album` no admin (PR #36, merge `fc1996a`). Não houve entrada própria no progresso.
- **2026-12-10** – `70a4977` progresso de 2026-12-09. T22: `2e78ab4` álbuns de um artista e `48c9db3` status (PRs #31 e #32, merges `66faa68` e `09a464b`). T23: `f418c8a` README com `curl` e `53ff2e3` status (PR #33, merge `54eb8f2`). E7 no backlog: `3184857` (PR #34, merge `c93bde6`).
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
- PRs até o #49 mergeados; `origin/main` em `5d820fb`. A `main` local está em `fc1996a` (falta `git pull`), e a branch atual é a `t29-schema`, já mergeada.
- `python manage.py test`: 127 testes, OK (rodado no fechamento).
- A migração `0007` (T26) **não está aplicada no `db.sqlite3` local**: falta rodar `python manage.py migrate`. Ela não tem SQL, então a API funciona sem ela, mas o `runserver` avisa.
- E0 a E5 concluídas. Da E6, a T23 está feita e a T24 fica para depois da E7 e da T33. Da E7, faltam a T30 e a T31. Da E8, a T32 está em espera.
- Abrir `/api-auth/login/` sem `?next=` leva a `/accounts/profile/` (404) depois do login. Pelo link da API navegável, não acontece.
- O schema não mostra o limite de 1900 ao ano atual em `ano_lancamento` (ADR 0013).
- Um ano negativo responde com duas mensagens em `ano_lancamento`: a do validador e a padrão do DRF (ADR 0011). Nenhum CA cobre esse caso.
- Nesta máquina, o `git push`/`fetch` por SSH falha no Claude Code, porque a chave pede senha. Os pushes da sessão foram feitos por HTTPS com o token do `gh`, sem mudar o remote.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).
- O Black não está instalado no `.venv` (ADR 0004): o limite de 88 caracteres é conferido à mão. `test_login.py:15` tem 89 caracteres (anterior à T26).

### Próximos passos
1. Commitar este fechamento, atualizar a `main` local (`git checkout main && git pull`) e rodar `python manage.py migrate`.
2. **T30 – Swagger UI**: branch `t30-swagger`. `SpectacularSwaggerView` em `/api/docs/`. CA: logado por sessão → 200 em HTML; sem credencial → 401; o schema declara `tokenAuth` e `cookieAuth`; conferido à mão, em "Authorize", com `Token <chave>`, o "Try it out" de `GET /api/albuns/?sem_nota=true` → 200.
3. Depois: T31 (documentar as interfaces de teste), T33 (busca) e T24 (roteiro de aceite).
4. Opcional: apagar as branches locais já mergeadas (`t25-admin`, `t26-validadores`, `t27-avaliado-em-admin`, `t28-sessao`, `docs-progresso-changelog`, `docs-progresso-t26`, `backlog-e8-producao`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- **Login sem `?next=`:** definir `LOGIN_REDIRECT_URL = "/api/"` resolveria o 404. Não está em nenhum CA; decidir até a T31, que vai documentar o login no README.
