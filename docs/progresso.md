# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-12-03

### Feito
- **T05 – Model `Artista`** concluída e mergeada em `main` (PR #7, merge `8b2db37`).
  - `1bf7145` T05: cria o model Artista — `nome` (`max_length=200`), `UniqueConstraint(Lower("nome"))`, migração `0001_initial` e testes do model.
- **T06 – CRUD de `/api/artistas/`** concluída e mergeada em `main` (PR #8, merge `44b4dc3`).
  - `64d4605` T06: CRUD de /api/artistas/ — `ArtistaSerializer`, `ArtistaViewSet`, `DefaultRouter` em `biblioteca/urls.py`; testes `ArtistaApiTests` e `PaginacaoArtistaTests`; ordem por `Lower("nome")` com a migração `0002_alter_artista_options`; formatação com Black; `coverage` no `requirements-dev.txt`.
- ADR 0004 (aceita): Black com a configuração padrão, só pela extensão do VS Code.
- ADR 0005 (aceita): ordem padrão dos artistas sem diferenciar caixa (`Lower("nome")`); registra que `?ordering=nome` volta a diferenciar.
- `/sincronizar-docs` e revisão de código (`/ship`, só revisão): corrigidos a migração faltando, o teste de ordem (agora com "beatles"), o estilo da migração e do `admin.py` e o status no BACKLOG. Docs: README ganhou a seção "Como usar".
- Fechamento da sessão (este diário, status no BACKLOG e bloco da T06 no CHANGELOG): sem commit.

### Anteriores
- **2026-12-02** – Docs: `84740b2` skill `/iniciar-sessao` e correção de inconsistências (PR #6, merge `129f8be`).
- **2026-11-28** – T04: `829b7c4` endpoint do token e `ee6b437` senha dos testes com `secrets` (PR #4, merge `9af4ca8`); ADR 0003; `06af99b` progresso, ADRs em `docs/decisoes/` e skills versionadas (PR #5, merge `bb130ba`).
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- Na branch `t06-artistas`, já mergeada (PR #8). O `origin/main` está em `44b4dc3`; o `main` local ainda está em `9af4ca8` (6 commits atrás).
- `python manage.py test`: 19 testes, OK. `makemigrations --check`: sem mudanças pendentes.
- E0 (T01–T04) concluída; em E1, T05 e T06 concluídas.
- Conhecido e deixado para as próximas tarefas: nome repetido com outra caixa via API → 500 (`IntegrityError`), resolvido na T07; não há teste de 401 em `/api/artistas/` (vem na T08).
- Mudanças nos docs desta sessão de fechamento: sem commit.

### Próximos passos
1. Atualizar o `main` local (`git checkout main && git pull`) e apagar as branches locais já mergeadas (`docs-encerra-sessao-11-28`, `docs-iniciar-sessao`, `t05-artista`, `t06-artistas`).
2. **T07 – Validar o nome do artista**: branch `t07-valida-nome`; `validate_nome` no `ArtistaSerializer` excluindo a própria instância; CA: sem `nome` ou só espaços → 400; duplicado em qualquer caixa → 400 com `"Já existe um artista com esse nome."`; editar mantendo o próprio nome → 200.
3. Depois: T08 (exigir token em `/api/artistas/`: sem header ou token inválido → 401) e E2 a partir da T09 (model `Album`).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- **Ordem dos álbuns (T09):** usar `Lower("titulo")`, como nos artistas (ADR 0005), ou manter `["titulo"]` como está no BACKLOG?
