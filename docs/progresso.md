# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-19

### Feito
- **T30 – Swagger UI** concluída em 2026-12-18 (PR #51, merge `ff0e549`).
  - `05283c4` T30: `SpectacularSwaggerView` em `/api/docs/` (rota `swagger_ui`), testes `SwaggerUITests` em `test_sessao.py` (200 em HTML com sessão, 401 com `WWW-Authenticate: Token`) e `test_declara_token_e_sessao_como_seguranca` em `test_schema.py`. O "Authorize" com `Token <chave>` e o "Try it out" de `?sem_nota=true` foram conferidos à mão (200).
- **T31 – Documentar as interfaces de teste** concluída (PR #52, merge `acf33ff`). Fecha o épico E7.
  - `35479a8` T31: seção "Testando pelo navegador" no README (admin, API navegável e Swagger), "Estado atual" do README em 4 linhas, rotas `/api/docs/` e `/admin/` no CLAUDE.md, bloco da T31 no CHANGELOG com o resumo da E7. Entraram junto duas correções do `/sincronizar-docs`: o status da T30 cita o PR #51 e a linha do admin no README remete à seção nova.
- **Login sem `?next=`:** decidido documentar o 404 em `/accounts/profile/` no README, sem definir `LOGIN_REDIRECT_URL` (registrado no CHANGELOG da T31).
- A `main` local foi atualizada com o GitHub antes de criar cada branch, e a migração `0007` já aparece aplicada no `db.sqlite3` local (`showmigrations`).

### Anteriores
- **2026-12-17** – T27: `b91236b` e `2168f46` (PR #47, merge `203ce0e`), com `3194199` progresso de 2026-12-12 (PR #46, merge `a26581c`) e `15100df` épico E8. T32 em espera (`simplejwt` sem suporte ao Django 6.1). T28: `5f21d2a`, `1de4609` e `b7ab3e8` (PR #48, merge `4c383ec`); ADR 0012. T29: `78f9861` e `082ed1f` (PR #49, merge `5d820fb`). Fechamento commitado em 2026-12-18: `e596ea6` e `812ffdb`, com a ADR 0013 (PR #50, merge `97722e0`).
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
- PRs até o #52 mergeados; `origin/main` em `acf33ff`. A `main` local está em `ff0e549` (falta o merge do PR #52), e a branch atual é a `t31-docs`, já mergeada.
- `python manage.py test`: 130 testes, OK (rodado no fechamento).
- E0 a E5 e E7 concluídas. Da E6, a T23 está feita e a T24 fica para depois da T33. Da E8, a T32 está em espera e a T33 é a próxima.
- O schema não mostra o limite de 1900 ao ano atual em `ano_lancamento` (ADR 0013).
- Um ano negativo responde com duas mensagens em `ano_lancamento`: a do validador e a padrão do DRF (ADR 0011). Nenhum CA cobre esse caso.
- Nesta máquina, o `git push`/`fetch` por SSH falha no Claude Code, porque a chave pede senha. Os pushes e a atualização da `main` foram feitos por HTTPS com o token do `gh`, sem mudar o remote.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).
- O Black não está instalado no `.venv` (ADR 0004): o limite de 88 caracteres é conferido à mão. `test_login.py:15` tem 89 caracteres (anterior à T26).
- O Swagger UI carrega os arquivos de um CDN: sem internet, `/api/docs/` não abre.

### Próximos passos
1. Commitar este fechamento numa branch de docs e atualizar a `main` local.
2. **T33 – Busca por texto (`?search=`)**: branch `t33-busca`. `SearchFilter` com `titulo` e `artista__nome` nos álbuns e `nome` nos artistas (o `AlbumViewSet` define os próprios `filter_backends`). CA: `?search=computer` acha "OK Computer", `?search=radiohead` acha os álbuns do artista, `/api/artistas/?search=radio` acha "Radiohead", funciona junto com filtros, ordenação e paginação, e o README mostra um exemplo.
3. Depois: T24 (roteiro de aceite) e o resto da E8 (T34 em diante).
4. Opcional: apagar as branches locais já mergeadas (`t25-admin` a `t31-docs`, `docs-progresso-changelog`, `docs-progresso-t26`, `docs-progresso-t29`, `backlog-e8-producao`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- Resolvida: **login sem `?next=`**. Na T31, o 404 foi documentado no README e o `LOGIN_REDIRECT_URL` não foi definido (CHANGELOG da T31).
