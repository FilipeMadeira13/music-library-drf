# CLAUDE.md

API REST pessoal para catalogar álbuns de música, dar notas e organizá-los por artista.
É um projeto de **aprendizado de Django REST Framework** e de portfólio, com um único usuário (mais um de demonstração, só de leitura, na T39).

- O que o sistema deve fazer: [docs/REQUIREMENTS.md](docs/REQUIREMENTS.md) (RF01–RF17, RNF01–RNF11).
- Como e em que ordem construir: [docs/BACKLOG.md](docs/BACKLOG.md) (tarefas T01–T40, com critérios de aceite).
- Decisões de arquitetura: [docs/decisoes/](docs/decisoes/). Mudanças: [CHANGELOG.md](CHANGELOG.md) (atualize ao fechar cada tarefa).
- Onde paramos: [docs/progresso.md](docs/progresso.md). No início da sessão, rode `/iniciar-sessao` (lê os docs e ADRs, confere com o código e resume onde paramos, sem editar); ao encerrar, rode `/encerrar-sessao` (atualiza progresso, status no BACKLOG, CLAUDE.md e ADRs, e mostra o diff sem commitar).

Esses dois arquivos são a fonte da verdade. Se algo aqui conflitar com eles, valem eles. Se uma tarefa pedir algo que não está nos documentos, pergunte antes de inventar.

## Como trabalhar neste projeto

- **Uma tarefa do backlog por vez**, na "Ordem sugerida" do backlog (não é a ordem dos números: a T24 vem depois da E7 e da T33; a T32 está em espera). Antes de começar, leia os critérios de aceite (CA) da tarefa e as "Decisões tomadas" do backlog.
- **Não adiante tarefas futuras.** Ex.: em T06 não implemente a validação de T07 nem o 409 de T16.
- Ao terminar, marque os CA cumpridos com `[x]` no `BACKLOG.md`.
- Uma branch por tarefa (ex.: `t03-drf`), commit com prefixo da tarefa (ex.: `T03: configura o DRF`). Não faça commit nem push sem pedido.
- Como o objetivo é aprender, explique de forma curta o *porquê* das escolhas de DRF (serializer vs. view, validação, filtros), sem esconder a lógica em abstrações desnecessárias.
- Fique no escopo. **Fora do escopo:** recomendações, Last.fm/Spotify, faixas e playlists, bibliotecas de vários usuários, frontend/templates, histórico de notas. PostgreSQL, Docker, CI e deploy só nas tarefas da E8.

## Definição de pronto (toda tarefa)

1. Todos os CA da tarefa cobertos por testes ou conferidos com um request.
2. `python manage.py test` passa.
3. Todo endpoint novo exige token (sem token → 401).
4. Erros de validação → 400 indicando o campo inválido.

## Stack e comandos

- Python + Django 6.1 + DRF + django-filter + drf-spectacular + python-dotenv. Banco SQLite (`db.sqlite3`) até a T34, que troca por PostgreSQL. Por enquanto, só roda localmente.
- Dependências fixadas em `requirements.txt`; adicione novas lá com versão exata.
- Ferramentas só de desenvolvimento (stubs de tipagem para o editor, `coverage`) ficam em `requirements-dev.txt`, que inclui o `requirements.txt` (ADR 0003). Nunca gere o `requirements.txt` com `pip freeze`: ele puxaria essas ferramentas junto.
- Formatação: Black com a configuração padrão (ADR 0004). Código novo segue esse estilo: aspas duplas, linhas de até 88 caracteres, vírgula no fim de listas quebradas.

```bash
source .venv/bin/activate          # ou o virtualenv local
pip install -r requirements.txt
cp .env.example .env               # e preencha DJANGO_SECRET_KEY
python manage.py makemigrations biblioteca
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
python manage.py test              # roda todos os testes
python manage.py test biblioteca.tests.test_api   # um arquivo só
python manage.py test biblioteca.tests.test_api.ArtistaApiTests   # uma classe só
python manage.py spectacular --validate --file /tmp/schema.yaml   # valida o schema
```

## Estrutura

- `setup/` – projeto Django (`settings.py`, `urls.py`).
- `biblioteca/` – o único app: models, serializers, views, filtros e testes.
- Rotas da API sob `/api/` via `DefaultRouter` em `biblioteca/urls.py` (incluído em `setup/urls.py`). Token em `POST /api/token/` (`obtain_auth_token`). Login por sessão, para a API navegável, em `/api-auth/`. Schema OpenAPI em `/api/schema/` (rota `schema`) e Swagger UI em `/api/docs/` (rota `swagger_ui`), os dois com autenticação. Admin do Django em `/admin/`.
- Todo `router.register` passa `basename` explícito, no singular e minúsculo, sem acento (`basename="artista"`, `basename="album"`). Os nomes das rotas saem dele (`artista-list`, `album-detail`) e os testes usam esses nomes com `reverse()`.

## Convenções

- **Português sem acento** em URLs, nomes de campos, parâmetros e nomes de models: `artistas`, `albuns`, `ano_lancamento`, `avaliado_em`, `sem_nota`. Mensagens de erro ao usuário em português com acento.
- Segredos só por variável de ambiente (`DJANGO_SECRET_KEY`, carregada do `.env`). Nunca escreva chaves no código; `.env` e `db.sqlite3` não vão para o git.
- Configuração global do DRF (`REST_FRAMEWORK` em `settings.py`): `TokenAuthentication` e depois `SessionAuthentication` (nessa ordem, para o 401 não virar 403; ADR 0012), `IsAuthenticated`, `PageNumberPagination` com `PAGE_SIZE = 20`, `DjangoFilterBackend`, `SearchFilter` e `OrderingFilter`. Não sobrescreva isso por view sem motivo. O `AlbumViewSet` define os próprios `filter_backends` (por causa do `AlbumOrderingFilter`): um filtro global novo precisa entrar lá também.
- Schema (`drf-spectacular`): `SERVE_PERMISSIONS` exige autenticação nas rotas de documentação. Se a resposta de uma view não for a do `serializer_class` (ex.: uma `@action`), corrija com `extend_schema` e teste o conteúdo em `test_schema.py` (ADR 0013).
- Localização: `LANGUAGE_CODE = "pt-br"`, `TIME_ZONE = "America/Fortaleza"`, `USE_TZ = True` (RNF08). As mensagens padrão do Django/DRF saem em português (ex.: `"Este campo é obrigatório."`); testes que conferem essas mensagens devem esperar o texto em português.
- `INSTALLED_APPS` deve conter `rest_framework`, `rest_framework.authtoken` (caminho completo), `django_filters`, `drf_spectacular` e `biblioteca.apps.BibliotecaConfig`.
- `.env` carregado por `python-dotenv`; `DJANGO_SECRET_KEY` ausente ou vazia → `ImproperlyConfigured` (ADR 0001).

## Modelo de dados

Campos e constraints: BACKLOG T05 e T09. `avaliado_em` é somente leitura na API. Não existe tabela de histórico de notas.

## Regras de negócio (todas precisam de teste)

- **Unicidade sem diferenciar caixa**: nome do artista e título+artista+ano de lançamento ("sem ano" conta como um valor, ADR 0008). O DRF não valida sozinho constraints com `Lower()`; escreva a validação no serializer (`validate_nome`, `validate`), excluindo a própria instância na edição.
  - Mensagens: `"Já existe um artista com esse nome."` e, na chave `titulo`, `"Este artista já tem um álbum com esse título e ano de lançamento."` ou `"Este artista já tem um álbum com esse título sem ano de lançamento."`
- **Nota e ano**: validadores em `biblioteca/validators.py`, ligados aos campos do model; o serializer e o admin os herdam (ADR 0011). Não repita essas regras no serializer.
- **Nota**: número inteiro de 0 a 10, opcional (`null` = "quero ouvir"). Valores inválidos → `{"nota": ["A nota deve ser um número inteiro de 0 a 10."]}`. A API devolve a nota como número (`7`, ADR 0010).
- **Ano de lançamento**: entre 1900 e o ano atual, calculado na hora no fuso local com `timezone.localdate().year` (nunca fixo, nem nos testes). Não use `timezone.now().year`: ele devolve o ano em UTC, que vira 3h antes da meia-noite local.
- **`avaliado_em`**: recebe `timezone.now()` quando a nota é dada pela primeira vez ou muda de valor; não muda se a mesma nota for reenviada ou se o `PATCH` não tocar em `nota`; volta a `null` quando a nota é removida. A regra fica em `calcular_avaliado_em` (`biblioteca/avaliacao.py`), usada pelo serializer e pelo `AlbumAdmin.save_model`.
- **Proteção do artista**: apagar artista com álbuns → **409** com `{"detail": "Artista possui álbuns e não pode ser apagado."}` (tratar `ProtectedError` no `destroy`).

## Consulta de álbuns

Filtros, ordenação e busca: BACKLOG T17–T22 e T33 (um `AlbumFilter` do django-filter; `?artista=` inexistente → 400).

## Testes

- No pacote `biblioteca/tests/`, um arquivo por assunto: `test_models.py`, `test_login.py`, `test_sessao.py`, `test_schema.py`, `test_api.py`, `test_paginacao.py`, `test_admin.py`. Arquivos novos devem começar com `test` para o Django encontrá-los. Testes de endpoint usam `APITestCase` com autenticação por token (os de login por sessão ficam em `test_sessao.py`); testes do admin usam `TestCase` com `client.force_login`; testes só de model/ORM usam `TestCase`.
- Toda classe e todo método de teste têm uma docstring curta, em português, dizendo o que é verificado.
- Para `avaliado_em`, fixe a hora com `unittest.mock.patch("django.utils.timezone.now")`.
  Para o patch funcionar, o código precisa chamar `timezone.now()` (com `from django.utils import timezone`), nunca `from django.utils.timezone import now`.
- Teste os casos de borda listados nos CA (ex.: notas `7.5`, `11`, `-1`, `10.5`, `"abc"`; anos 1899, 1900, ano atual e ano atual + 1).

## Modo de trabalho

- Estou aprendendo: não escreva a solução antes de eu tentar.
- Quando eu pedir ajuda, dê primeiro uma dica ou faça uma pergunta.
- Revise meu código apontando o problema e o motivo; eu faço a correção.
- Só escreva código completo se eu pedir "pode escrever".
- Ciclo de cada tarefa: `/iniciar-sessao`, `/planejar-tarefa`, testes e `/revisar-testes`,
  código (com `/dica` ou `/investigar-erro` se travar), `/code-review`,
  `/explicar-codigo`, commit e `/encerrar-sessao`.