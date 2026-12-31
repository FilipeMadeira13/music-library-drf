# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-30

### T24 – Roteiro de aceite
Executado à mão pelo Filipe no Swagger (`/api/docs/`), com token, no banco local. Artista usado: Sufjan Stevens. Resultado informado por ele em 2026-12-30: todos os passos deram certo.

| Passo | Resultado esperado | Resultado |
|---|---|---|
| Cadastrar um artista (`POST /api/artistas/`) | 201 | OK |
| Cadastrar alguns álbuns dele (`POST /api/albuns/`) | 201 | OK |
| Dar nota a um álbum (`PATCH /api/albuns/<id>/`) | 200, com `avaliado_em` preenchido | OK |
| Enviar as notas 7.5, 11 e -1 | 400 na chave `nota` | OK |
| Ver a lista "quero ouvir" (`?sem_nota=true`) | 200, só álbuns sem nota | OK |
| Ver os álbuns por nota (`?ordering=-nota`) | 200, da maior para a menor, sem nota no fim | OK |
| Ver os álbuns do artista (`/api/artistas/<id>/albuns/`) | 200, só os álbuns dele | OK |

### T24 – Regras de negócio e seus testes
Arquivos em `biblioteca/tests/`. A tabela cita os testes principais de cada regra, não todos.

| Regra | API (`test_api.py`) | Model (`test_models.py`) | Admin (`test_admin.py`) |
|---|---|---|---|
| Nota inteira de 0 a 10 (T14, T26) | `NotaAlbumTests` | `AlbumValidadoresTests.test_nota_fora_de_0_a_10_da_erro_na_chave_nota` | `AdminTests.test_nota_11_no_formulario_mostra_erro_no_campo_nota` |
| Ano entre 1900 e o atual (T12, T26) | `AnoLancamentoAlbumTests` | `AlbumValidadoresTests.test_ano_fora_do_intervalo_da_erro_na_chave_ano_lancamento` | `AdminTests.test_ano_invalido_mostra_erro_no_campo_ano_lancamento` |
| Nome de artista único (T07) | `ValidacaoNomeArtistaTests` | `ArtistaModelTests.test_nome_duplicado_levanta_erro_de_integridade` | `AdminTests.test_nome_duplicado_com_outra_caixa_mostra_erro` |
| Título único por artista e ano (T13) | `TituloUnicoAlbumTests` | `AlbumModelTests.test_titulo_e_ano_duplicados_levantam_erro_de_integridade` e `test_titulo_duplicado_sem_ano_levanta_erro_de_integridade` | `AdminTests.test_album_duplicado_mostra_erro_de_duplicacao` (só com ano) |
| `avaliado_em` automático (T15, T27) | `AvaliadoEmAlbumTests` | – (a regra não fica no model) | `AvaliadoEmAdminTests` |
| Artista com álbuns não pode ser apagado (T16) | `ProtecaoArtistaTests` | `AlbumModelTests.test_apagar_artista_com_albuns_levanta_erro_de_protecao` | `AdminTests.test_apagar_artista_com_albuns_e_bloqueado` |

Reforços possíveis no admin, fora dos CA: álbum duplicado sem ano, erros na tela de edição e ano válido salvo pelo formulário.

## 2026-12-29

### Feito
- **T33 – Busca por texto** concluída em 2026-12-25 (PR #54, merge `78a2dfe`).
  - `1381251` T33: `SearchFilter` em `/api/albuns/` (título e nome do artista) e `/api/artistas/` (nome), com testes, exemplos no README e bloco no CHANGELOG.
- **Skills de estudo e testes** (PR #55, merge `763bdbc`).
  - `cc51d2d` Testes: `test_409_mantem_artista_e_albuns` confere também o status 409; o `setUp` do `AdminTests` cria mais dois álbuns.
  - `7175797` Docs: skills `/planejar-tarefa`, `/revisar-testes`, `/dica`, `/investigar-erro`, `/explicar-codigo` e `/entrevista`, permissões em `.claude/settings.json` e o ciclo de cada tarefa no CLAUDE.md.
- **Limpeza de branches:** apagadas as 14 branches locais já mergeadas e, no GitHub, `docs-skills-estudo`, `t21-combina-filtros` e `t22-albuns-do-artista`. Só resta a `main`.

### Anteriores
- **2026-12-19** – T30 (concluída em 2026-12-18): `05283c4` Swagger UI em `/api/docs/` (PR #51, merge `ff0e549`). T31: `35479a8` documenta as interfaces de teste e fecha a E7 (PR #52, merge `acf33ff`); o 404 do login sem `?next=` foi documentado no README, sem definir `LOGIN_REDIRECT_URL`. Fechamento commitado em 2026-12-21: `e966e50` (PR #53, merge `65b3238`).
- **2026-12-17** – T27: `b91236b` e `2168f46` (PR #47, merge `203ce0e`), com `3194199` progresso de 2026-12-12 (PR #46, merge `a26581c`) e `15100df` épico E8. T32 em espera (`simplejwt` sem suporte ao Django 6.1). T28: `5f21d2a`, `1de4609` e `b7ab3e8` (PR #48, merge `4c383ec`); ADR 0012. T29: `78f9861` e `082ed1f` (PR #49, merge `5d820fb`). Fechamento commitado em 2026-12-18: `e596ea6` e `812ffdb`, com a ADR 0013 (PR #50, merge `97722e0`).
- **2026-12-12** – T26: `94e2ac7` validadores reutilizáveis de nota e ano e `4f72044` status (PR #37, merge `cf5275f`); ADR 0011.
- **2026-12-11** – Escrita em `c390e40` (PR #35, merge `036425a`): progresso de 2026-12-10 e limpeza do CHANGELOG. T25: `8600f4a` `.gitignore` ignora `.vscode/` e `1cd1981` registra `Artista` e `Album` no admin (PR #36, merge `fc1996a`). Não houve entrada própria no progresso.
- **2026-12-10** – `70a4977` progresso de 2026-12-09. T22: `2e78ab4` álbuns de um artista e `48c9db3` status (PRs #31 e #32, merges `66faa68` e `09a464b`). T23: `f418c8a` README com `curl` e `53ff2e3` status (PR #33, merge `54eb8f2`). E7 no backlog: `3184857` (PR #34, merge `c93bde6`).
- **2026-12-09** – Rotas com `basename` explícito: `c1e6567` e `561fe81` progresso (PR #29, merge `0b0143d`). T21: `aad3ad4` filtros e ordenação combinados (PR #30, merge `ebcd1d4`); o commit de status ficou fora do merge.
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
- PRs até o #55 mergeados. A `main` local está em `763bdbc`, igual à do GitHub, e é a branch atual. Este fechamento está sem commit.
- `python manage.py test`: 134 testes, OK (rodado no fechamento, com `--parallel`).
- E0 a E5 e E7 concluídas. Da E6, falta só a T24, que é a próxima. Da E8, a T33 está feita, a T32 está em espera e a T34 em diante vem depois da T24.
- O schema não mostra o limite de 1900 ao ano atual em `ano_lancamento` (ADR 0013).
- Um ano negativo responde com duas mensagens em `ano_lancamento`: a do validador e a padrão do DRF (ADR 0011). Nenhum CA cobre esse caso.
- Nesta máquina, o `git push`/`fetch` por SSH falha no Claude Code, porque a chave pede senha. Os pushes e a atualização da `main` foram feitos por HTTPS com o token do `gh`, sem mudar o remote. Por isso a referência local `origin/main` fica atrasada ("ahead 5") até um `git fetch --prune` no terminal.
- `?ordering=nome` nos artistas ainda diferencia a caixa (limitação aceita na ADR 0005).
- O Black não está instalado no `.venv` (ADR 0004): o limite de 88 caracteres é conferido à mão. `test_login.py:15` tem 89 caracteres (anterior à T26).
- O Swagger UI carrega os arquivos de um CDN: sem internet, `/api/docs/` não abre.

### Próximos passos
1. Commitar este fechamento numa branch de docs.
2. **T24 – Roteiro de aceite e cobertura dos testes**: branch `t24-aceite`. CA: roteiro manual executado (com `curl` ou pelo Swagger), pelo menos um teste para cada regra de negócio (nota, unicidade, data de avaliação, proteção do artista e regras no admin) e `python manage.py test` passando. Começar com `/planejar-tarefa T24`.
3. Depois: T34 (PostgreSQL) e o resto da E8.

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
