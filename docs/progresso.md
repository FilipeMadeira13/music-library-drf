# Progresso

Diário curto das sessões: o que foi feito, onde paramos e o que vem depois.
Atualize ao encerrar cada sessão (a entrada mais recente fica no topo). A skill `/encerrar-sessao` faz isso.

## 2026-11-28

### Feito
- **T04 – Endpoint do token** concluída e mergeada em `main` (PR #4, merge `9af4ca8`).
  - `829b7c4` T04: adiciona o endpoint do token — `POST /api/token/` (`obtain_auth_token`) em `setup/urls.py` e 4 testes em `LoginTests`; stubs de tipagem movidos para `requirements-dev.txt`.
  - `ee6b437` T04: gera a senha dos testes com `secrets` (falso positivo do GitGuardian no PR #4).
- ADR 0003 (aceita): stubs de tipagem só para o editor, sem `mypy`.
- Skill `/encerrar-sessao` criada em `.claude/skills/encerrar-sessao/` (sem commit).
- Pasta das ADRs renomeada para `docs/decisoes/` (sem commit).

### Anteriores
- **2026-11-27** – T03: `573733f` configura o DRF; `23ee712` CLAUDE.md, CHANGELOG e ADR 0001 (PR #2, merge `d139af6`); `77675e7` progresso.md, status no BACKLOG e ADR 0002 (PR #3, merge `4662b63`).
- **2026-11-26** – T01: `d768eac` first commit; `128e7df` `SECRET_KEY` no `.env` e README. T02: `864ae6a` lê `DJANGO_SECRET_KEY` do ambiente (PR #1, merge `7e9b12f`).

### Onde paramos
- Na branch `docs-encerra-sessao-11-28`; o commit `06af99b` (progresso, status, CHANGELOG, ADRs renomeadas e skills) já está em `main`. `python manage.py test`: 4 testes, OK.
- E0 (T01–T04) concluída.
- `.claude/skills/` (`sincronizar-docs` e `encerrar-sessao`) versionada em `06af99b`.
- `biblioteca/` ainda sem models.

### Próximos passos
1. **T05 – Model `Artista`**: branch `t05-artista`; campo `nome`, `UniqueConstraint(Lower("nome"))`, `Meta.ordering = ["nome"]`; CA: migração aplicada, `str(artista)` devolve o nome, "Radiohead" + "radiohead" no ORM → `IntegrityError`.
2. Depois, E1: T06 (CRUD `/api/artistas/`) → T07 (validar nome) → T08 (exigir token).

### Dúvidas em aberto
- **Testes da T03:** aprovado escrever um teste de configuração; ainda não foi escrito.
- ~~Pasta das ADRs~~: resolvida, renomeada para `docs/decisoes/`.
- ~~Skills no git~~: resolvida, `.claude/skills/` será versionada (projeto de portfólio).
- ~~Branches locais `t02-secret-key` e `t03-drf`~~: resolvida, já foram apagadas (só resta `main`).
