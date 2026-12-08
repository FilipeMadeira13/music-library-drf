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
- Fechamento da sessão: este diário (sem commit).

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
- PRs #21 e #22 mergeados; `origin/main` em `f80c262`. A `main` local ainda está em `b921a02` (falta `git pull`), e a branch atual é a `t15-avaliado-em`, já mergeada.
- `python manage.py test`: 72 testes, OK (rodado no fechamento). Migrações aplicadas até a `0005` no banco local, nenhuma pendente.
- E0 a E3 concluídas; a próxima é a E4 (proteção do artista).
- Conhecido e deixado para a próxima tarefa: o `DELETE` de um artista com álbuns ainda não trata o `ProtectedError` (T16).
- `avaliado_em` só é preenchido pela API: mudar a nota direto no ORM não atualiza o campo.
- `biblioteca/models.py` continua fora do estilo do Black (linha 24, o `ForeignKey`, com 89 caracteres); pela ADR 0004 basta salvá-lo no VS Code.

### Próximos passos
1. Atualizar a `main` local e commitar este fechamento.
2. **T16 – Recusar a remoção de artista com álbuns**: branch `t16-protege-artista`; CA: `DELETE` de artista com álbuns → 409 com `{"detail": "Artista possui álbuns e não pode ser apagado."}`; artista e álbuns continuam no banco; depois de apagar os álbuns, o `DELETE` → 204. Tratar `ProtectedError` no `destroy` do `ArtistaViewSet`.
3. Depois: E5 (consulta), começando pela T17 (`AlbumFilter` com `?artista=<id>`; id inexistente → 400).
4. Opcional: apagar as branches locais já mergeadas (`t14-validar-nota` e `t15-avaliado-em`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
