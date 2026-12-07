# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-07

### Feito
- **Docstrings nos testes** e fechamento da sessão de 2026-12-05 (PR #16, merge `77a4b03`).
  - `bbdcf19` Adiciona docstrings aos testes e atualiza o progresso — convenção das docstrings e nota da ADR 0007 no CLAUDE.md.
- **T11 – Campos obrigatórios do álbum** concluída (PR #17, merge `2a33118`).
  - `bb33249` T11: testa os campos obrigatórios do álbum — `CamposObrigatoriosAlbumTests`; sem mudança de código (o `ModelSerializer` tira as regras do model).
  - `384573c` T11: status no BACKLOG aponta o PR #17.
- **T12 – Validar o ano de lançamento** concluída (PR #18, merge `6a79865`).
  - `0f95a97` T12: valida o ano de lançamento — `AlbumSerializer.validate_ano_lancamento` (1900 até o ano atual no fuso local); `AnoLancamentoAlbumTests`.
  - `38f4068` T12: status no BACKLOG aponta o PR #18.
- **T13 – Título único por artista e ano** concluída (PR #19, merge `11290ed`).
  - `a45e4d8` T13: título único por artista e ano — `AlbumSerializer.validate`, migração `0004_album_titulo_unico_com_ano`, `TituloUnicoAlbumTests`; ADR 0008 (álbuns homônimos de anos diferentes são aceitos); título repetido deixa de responder 500 (agora 400).
  - `3a71139` T13: status no BACKLOG aponta o PR #19.
- Fechamento da sessão: este diário e a ADR 0009 (caixa ignorada só em letras sem acento), na branch `progresso-t13`.

### Anteriores
- **2026-12-05** – T07: `053b385` valida o nome do artista e `8cb7c58` status (PR #11, merge `3021cb4`); `3f2b204` progresso e CHANGELOG (PR #12, merge `d3ea8da`). T08: `56adc25` testes de autenticação e `a75df06` status (PR #13, merge `af51052`). T09: `447502b` model `Album` e `2690ee3` status (PR #14, merge `4b672c2`); ADR 0006. T10: `073f2b2` CRUD de `/api/albuns/` e `66fddfc` status (PR #15, merge `6c17620`); ADR 0007.
- **2026-12-04** – `36385e9` progresso, status e CHANGELOG da T06 (PR #9, merge `92ef54e`); `d450cbe` testes separados no pacote `biblioteca/tests/` (PR #10, merge `4eede22`).
- **2026-12-03** – T05: `1bf7145` model `Artista` (PR #7, merge `8b2db37`). T06: `64d4605` CRUD de `/api/artistas/` (PR #8, merge `44b4dc3`); ADRs 0004 (Black) e 0005 (ordem sem caixa).
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- `main` em `11290ed`, igual ao `origin/main`. O fechamento da sessão está commitado na branch local `progresso-t13`, sem push nem PR.
- `python manage.py test`: 61 testes, OK (rodado no fechamento). Migrações aplicadas até a `0004` no banco local, nenhuma pendente.
- E0, E1 e E2 concluídas; a próxima é a E3 (avaliação).
- Conhecido e deixado para as próximas tarefas: a nota ainda não é validada em passos de 0.5 nem no intervalo de 0 a 10 (T14); `avaliado_em` ainda não é preenchido (T15).
- `biblioteca/models.py` continua fora do estilo do Black (linha 24, o `ForeignKey`, com 89 caracteres); pela ADR 0004 basta salvá-lo no VS Code.

### Próximos passos
1. Mergear `progresso-t13` em `main`.
2. **T14 – Validar a nota**: branch `t14-validar-nota`; CA: aceita `0`, `0.5`, `7`, `7.5`, `10`, `null` e campo ausente; recusa `7.3`, `11`, `-1`, `10.5` e `"abc"` → 400 na chave `nota`. Checar o passo com `Decimal`, não `float`.
3. **T15 – Preencher `avaliado_em`**: hora fixada nos testes com `patch("django.utils.timezone.now")`.
4. Depois: T16 (409 ao apagar artista com álbuns).
5. Opcional: apagar as branches locais já mergeadas (`docstrings-testes` e `t09-album` a `t13-titulo-unico`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- Resolvida: **letras acentuadas na unicidade** → limite do SQLite aceito: a caixa só é ignorada em letras sem acento (ADR 0009).
- Resolvida: **álbuns homônimos do mesmo artista** → únicos por título, artista e ano (ADR 0008, T13).
