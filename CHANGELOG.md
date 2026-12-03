# Changelog

Mudanças relevantes do projeto, da mais recente para a mais antiga.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Como o projeto não tem versões, cada bloco corresponde a uma tarefa do [backlog](docs/BACKLOG.md).

## [Não lançado]

### Adicionado
- Skill `/encerrar-sessao` (`.claude/skills/encerrar-sessao/`) para fechar a sessão atualizando progresso, BACKLOG, CLAUDE.md e ADRs.
- Skill `/iniciar-sessao` (`.claude/skills/iniciar-sessao/`): lê os docs e ADRs, confere com o código e resume onde paramos, sem editar.
- T05: model `Artista` (`nome` com `max_length=200`, `UniqueConstraint(Lower("nome"), name="artista_nome_unico")`, `Meta.ordering = ["nome"]`, `__str__` devolve o nome) e migração `biblioteca/migrations/0001_initial.py`.
- T05: testes `ArtistaTests` (`str(artista)` devolve o nome; "Radiohead" + "radiohead" no ORM → `IntegrityError`).

### Alterado
- CLAUDE.md aponta para `/encerrar-sessao` ao encerrar a sessão e para `/iniciar-sessao` ao começar.
- Docs: título da ADR 0003 cita `requirements-dev.txt`; T03 no BACKLOG usa `biblioteca.apps.BibliotecaConfig` em `INSTALLED_APPS`; "Onde paramos" do progresso.md diz que `06af99b` já está em `main`.
- Docs: BACKLOG ganha a decisão "Tamanho dos textos" (`max_length`: `nome` 200, `titulo` 200, `genero` 100), refletida nas descrições da T05 e da T09; CA da T05 marcados e "Status" atualizado (T05 em andamento, T06 próxima).
- Docs: README cita o model `Artista` no "Estado atual" e lista a skill `/iniciar-sessao`.
- CLAUDE.md: testes de endpoint usam `APITestCase` com token; testes só de model/ORM usam `TestCase`.
- Pasta das ADRs renomeada de `docs/adr/` para `docs/decisoes/` (o conteúdo das ADRs 0001–0003 não mudou); referências atualizadas no README, CLAUDE.md e nas skills. Os caminhos `docs/adr/...` nas entradas antigas deste CHANGELOG ficam como registro histórico.
- `.claude/skills/` passa a ser versionada; o README lista as skills e o `.gitignore` ignora `.claude/settings.local.json`.

## T04 – Endpoint para obter o token – 2026-11-28

### Adicionado
- `docs/progresso.md` com o diário das sessões.
- `docs/adr/0002-fuso-local-e-pt-br.md` (aceito).
- Seção "Status" no BACKLOG.
- T04: rota `POST /api/token/` (`obtain_auth_token`, nome `api_token`) em `setup/urls.py`.
- T04: testes `LoginTests` (token com credenciais válidas, mesmo token em duas chamadas, senha errada → 400, campos ausentes → 400 indicando `username` e `password`).
- `requirements-dev.txt` com os stubs de tipagem para o editor (`django-stubs`, `django-stubs-ext`, `djangorestframework-stubs`, `types-PyYAML`, `typing_extensions`); o `requirements.txt` continua só com o que a API precisa.
- `docs/adr/0003-stubs-de-tipagem.md` (aceito): stubs só para o editor, sem `mypy`.

### Alterado
- T04: `LoginTests` gera a senha do usuário de teste com `secrets.token_urlsafe` em vez de um literal (alerta de falso positivo do GitGuardian no PR #4).
- Docs: "Estado atual" e instalação dos stubs no README; status da T04 e CA cumpridos no BACKLOG; `requirements-dev.txt` no CLAUDE.md; "Onde paramos" no progresso.md.

### Removido
- Docstring padrão do `startproject` em `setup/urls.py`.

## T03 – Configurar o DRF – 2026-11-27

### Adicionado
- DRF configurado: `rest_framework`, `rest_framework.authtoken` e `django_filters` em `INSTALLED_APPS`.
- `REST_FRAMEWORK` global com `TokenAuthentication`, `IsAuthenticated`, `PageNumberPagination` (`PAGE_SIZE = 20`), `DjangoFilterBackend` e `OrderingFilter`.
- Tabela `authtoken_token` criada pelo `migrate`.
- RNF08 nos requisitos: fuso `America/Fortaleza` e idioma `pt-br`; o "ano atual" é o ano local.
- `CLAUDE.md` com as instruções do projeto para o Claude Code.
- `docs/adr/0001-python-dotenv-e-chave-vazia.md` (aceito).

### Alterado
- `LANGUAGE_CODE` de `en-us` para `pt-br`: as mensagens padrão do Django/DRF passam a sair em português.
- `TIME_ZONE` de `UTC` para `America/Fortaleza` (`USE_TZ = True` mantido; datas continuam gravadas em UTC).
- T12: o ano atual passa a ser `timezone.localdate().year` (antes `timezone.now().year`, que usa o ano em UTC).
- `DJANGO_SECRET_KEY` vazia agora também levanta `ImproperlyConfigured` (antes só a variável ausente).
- `.env.example` com `DJANGO_SECRET_KEY=` vazio, como pede o CA da T02.
- Docs: RNF08 na matriz de rastreabilidade e na T12; T10 passa a depender da T03; CA da T01/T02 citam python-dotenv e a chave vazia; RF15 com o prefixo `/api/`.
- CLAUDE.md enxugado: model e filtros apontam para o BACKLOG (T05, T09, T17–T22); aviso sobre como chamar `timezone.now()` para o patch dos testes funcionar.

## T02 – Ler a `SECRET_KEY` do ambiente – 2026-11-26

### Adicionado
- `python-dotenv` no `requirements.txt`; o `settings.py` carrega o `.env` da raiz.
- `.env.example` com a instrução para gerar a chave.
- `README.md` com instalação, execução e testes.

### Alterado
- `SECRET_KEY` lida de `DJANGO_SECRET_KEY`; sem ela o Django para com `ImproperlyConfigured`.

### Removido
- Chave `django-insecure-...` do código.

## T01 – Criar o projeto Django e o app `biblioteca` – 2026-11-26

### Adicionado
- Projeto Django `setup` e app `biblioteca` registrado.
- `requirements.txt` com Django, djangorestframework e django-filter em versões fixas.
- Banco SQLite (`db.sqlite3`) e `.gitignore` com virtualenv, `.env`, `db.sqlite3` e `__pycache__/`.
- `docs/REQUIREMENTS.md` e `docs/BACKLOG.md`.
