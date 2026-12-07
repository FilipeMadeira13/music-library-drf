# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-05

### Feito
- **T07 – Validar o nome do artista** concluída e mergeada em `main` (PR #11, merge `3021cb4`).
  - `053b385` T07: valida o nome do artista — `ArtistaSerializer.validate_nome` com `nome__iexact`, excluindo a própria instância na edição; 6 testes em `ValidacaoNomeArtistaTests` (`test_api.py`); corrige o 500 de nome repetido com outra caixa (agora 400).
  - `8cb7c58` T07: status no BACKLOG aponta o PR #11.
  - `/sincronizar-docs`: "Status" do BACKLOG e README atualizados (incluído no `053b385`). `3f2b204` progresso e CHANGELOG (PR #12, merge `d3ea8da`).
- **T08 – Exigir autenticação em `/api/artistas/`** concluída (PR #13, merge `af51052`).
  - `56adc25` T08: testa a autenticação em /api/artistas/ — `AutenticacaoArtistaTests`; sem mudança de código (a proteção vem da configuração global da T03).
  - `a75df06` T08: status no BACKLOG aponta o PR #13.
- **T09 – Model `Album`** concluída (PR #14, merge `4b672c2`).
  - `447502b` T09: cria o model Album — migração `0003_album`, `AlbumModelTests`; ADR 0006 (ordem dos álbuns por `Lower("titulo")`).
  - `2690ee3` T09: status no BACKLOG aponta o PR #14.
- **T10 – CRUD de `/api/albuns/`** concluída (PR #15, merge `6c17620`).
  - `073f2b2` T10: CRUD de /api/albuns/ — `AlbumSerializer` (`artista` como id, `avaliado_em` somente leitura), `AlbumViewSet` no router; testes `AlbumApiTests` e `AutenticacaoAlbumTests`; ADR 0007 (nota como texto no JSON); README, CA e Status no BACKLOG e CHANGELOG via `/sincronizar-docs`.
  - `66fddfc` T10: status no BACKLOG aponta o PR #15.
- Fechamento da sessão (este diário e a nota da ADR 0007 no CLAUDE.md): sem commit.

### Anteriores
- **2026-12-04** – `36385e9` progresso, status e CHANGELOG da T06 (PR #9, merge `92ef54e`); `d450cbe` testes separados no pacote `biblioteca/tests/` (PR #10, merge `4eede22`).
- **2026-12-03** – T05: `1bf7145` model `Artista` (PR #7, merge `8b2db37`). T06: `64d4605` CRUD de `/api/artistas/` (PR #8, merge `44b4dc3`); ADRs 0004 (Black) e 0005 (ordem sem caixa).
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- Na branch `t10-crud-albuns`, já mergeada (PR #15). O `origin/main` está em `6c17620`; o `main` local ainda está em `4b672c2` (3 commits atrás).
- `python manage.py test`: 43 testes, OK (rodado no fechamento).
- E0 e E1 concluídas; em E2, T09 e T10 concluídas.
- Conhecido e deixado para as próximas tarefas: título repetido no mesmo artista (com qualquer caixa) responde 500 via constraint do banco até a T13; ano e nota ainda sem validação (T12, T14).
- `biblioteca/models.py` não está no estilo do Black (linha do `ForeignKey` com mais de 88 caracteres); pela ADR 0004 basta salvá-lo no VS Code.
- Mudanças nos docs desta sessão de fechamento: sem commit.

### Próximos passos
1. Atualizar o `main` local (`git checkout main && git pull`) e apagar as branches locais já mergeadas (`t09-album`, `t10-crud-albuns`).
2. **T11 – Campos obrigatórios do álbum**: branch `t11-campos-obrigatorios-album`; CA: sem `titulo` → 400 com `titulo`; sem `artista` ou com id inexistente → 400 com `artista`; só `titulo` e `artista` → 201 com `ano_lancamento`, `nota` e `avaliado_em` nulos e `genero` vazio. O `ModelSerializer` já deve cumprir isso sozinho; a tarefa tende a ser só de testes.
3. Depois: T12 (ano entre 1900 e `timezone.localdate().year`) e T13 (título único por artista, que tira o 500).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- Resolvida: **ordem dos álbuns** → `Lower("titulo")` (ADR 0006, T09).
