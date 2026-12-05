# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-05

### Feito
- **T07 – Validar o nome do artista** concluída e mergeada em `main` (PR #11, merge `3021cb4`).
  - `053b385` T07: valida o nome do artista — `ArtistaSerializer.validate_nome` com `nome__iexact`, excluindo a própria instância na edição; 6 testes em `ValidacaoNomeArtistaTests` (`test_api.py`); corrige o 500 de nome repetido com outra caixa (agora 400).
  - `8cb7c58` T07: status no BACKLOG aponta o PR #11.
- `/sincronizar-docs`: "Status" do BACKLOG e README ("Estado atual" e "Como usar") atualizados; nenhuma ADR nova (incluído no `053b385`).
- Fechamento da sessão (este diário e linha no CHANGELOG): sem commit.

### Anteriores
- **2026-12-04** – `36385e9` progresso, status e CHANGELOG da T06 (PR #9, merge `92ef54e`); `d450cbe` testes separados no pacote `biblioteca/tests/` (PR #10, merge `4eede22`).
- **2026-12-03** – T05: `1bf7145` model `Artista` (PR #7, merge `8b2db37`). T06: `64d4605` CRUD de `/api/artistas/` (PR #8, merge `44b4dc3`); ADRs 0004 (Black) e 0005 (ordem sem caixa).
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- Na branch `t07-valida-nome`, já mergeada (PR #11). O `origin/main` está em `3021cb4`; o `main` local ainda está em `4eede22` (3 commits atrás).
- `python manage.py test`: 25 testes, OK (rodado no fechamento).
- E0 (T01–T04) concluída; em E1, T05, T06 e T07 concluídas.
- Conhecido e deixado para a próxima tarefa: não há teste de 401 em `/api/artistas/` (vem na T08).
- Mudanças nos docs desta sessão de fechamento: sem commit (vão para uma branch de docs, como `docs-encerra-sessao-12-05`).

### Próximos passos
1. Atualizar o `main` local (`git checkout main && git pull`) e apagar as branches locais já mergeadas (`docs-encerra-sessao-12-03`, `testes-em-pacote`, `t07-valida-nome`).
2. **T08 – Exigir autenticação em `/api/artistas/`**: branch `t08-autenticacao-artistas`; CA: sem o header `Authorization` → 401; `Token invalido` → 401; token válido → 200; testes cobrindo lista, detalhe, criação e remoção.
3. Depois: E2 a partir da T09 (model `Album`), decidindo antes a ordem dos álbuns (ver dúvida abaixo).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- **Ordem dos álbuns (T09):** usar `Lower("titulo")`, como nos artistas (ADR 0005), ou manter `["titulo"]` como está no BACKLOG?
