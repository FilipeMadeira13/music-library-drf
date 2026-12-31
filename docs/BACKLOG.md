# Backlog: API de biblioteca pessoal de música

Baseado em [REQUIREMENTS.md](REQUIREMENTS.md). Cada tarefa leva cerca de 1h e tem critérios de aceite (CA) que podem ser conferidos com um teste automatizado ou com um request.

## Decisões tomadas

| Tema | Decisão |
|---|---|
| `avaliado_em` | `DateTimeField`. Só muda quando a nota é dada pela primeira vez ou quando o valor dela muda. |
| Nota | Número inteiro de 0 a 10, opcional. Sai como número no JSON (ADR 0010). |
| Unicidade | Nome do artista e trio título+artista+ano de lançamento, ignorando maiúsculas/minúsculas. "Sem ano" conta como um valor (ADR 0008). No SQLite, a caixa só é ignorada em letras sem acento (ADR 0009). |
| Apagar artista com álbuns | Responde **409 Conflict**. |
| Token | Obtido com `POST /api/token/` (`obtain_auth_token`). A T32 troca por JWT (`access` e `refresh`), se o `simplejwt` suportar o Django 6.1. |
| Paginação | `PageNumberPagination` com `page_size = 20`. |
| Ordem padrão | Artistas por `nome` e álbuns por `titulo`, sem diferenciar maiúsculas (ADRs 0005 e 0006). Nos álbuns, os empates saem por título e `pk`, também com `?ordering=`. |
| `?genero=` | Igual, ignorando maiúsculas (`iexact`). |
| Idioma | URLs, campos e parâmetros em português, sem acento. `LANGUAGE_CODE = "pt-br"`: as mensagens padrão do Django/DRF saem em português. |
| Fuso horário | `TIME_ZONE = "America/Fortaleza"` com `USE_TZ = True`. Datas são gravadas em UTC; o "ano atual" é o ano local (`timezone.localdate().year`). |
| Filtros | `django-filter`. |
| `?sem_nota=false` | Devolve só os álbuns com nota. |
| Campo de ordenação do ano | `ano_lancamento`. |
| `?artista=<id>` inexistente | Responde 400. |
| Tamanho dos textos | `max_length`: `Artista.nome` = 200, `Album.titulo` = 200, `Album.genero` = 100. Acima disso, a API responde 400 no campo. |
| Login no navegador | `SessionAuthentication` como 2ª classe global, depois da classe de token (JWT a partir da T32). Sem credencial, a resposta continua 401 (o `WWW-Authenticate` vem da 1ª classe). Login em `/api-auth/`. |
| Documentação OpenAPI | `drf-spectacular`: schema em `/api/schema/`, Swagger UI em `/api/docs/`. As duas rotas exigem autenticação. Os arquivos do Swagger UI vêm do CDN padrão. |
| Produção | Depois da versão local (T24), a API passa para PostgreSQL, Docker e uma URL pública (E8). |
| Acesso de demonstração | Usuário do grupo `demonstracao`, só de leitura, com dados de exemplo. Escrita → 403. |
| Regras no admin | O admin aplica as mesmas regras da API: nota, ano, unicidade e `avaliado_em`. |

## Status

Atualizado em 2026-12-31. Detalhes de cada sessão em [progresso.md](progresso.md).

| Tarefa | Status |
|---|---|
| T01, T02 | Concluídas (PR #1) |
| T03 | Concluída (PR #2) |
| T04 | Concluída (PR #4) |
| T05 | Concluída (PR #7) |
| T06 | Concluída (PR #8) |
| T07 | Concluída (PR #11) |
| T08 | Concluída (PR #13) |
| T09 | Concluída (PR #14) |
| T10 | Concluída (PR #15) |
| T11 | Concluída (PR #17) |
| T12 | Concluída (PR #18) |
| T13 | Concluída (PR #19) |
| T14 | Concluída (PR #21) |
| T15 | Concluída (PR #22) |
| T16 | Concluída (PR #23) |
| T17 | Concluída (PR #24) |
| T18 | Concluída (PR #25) |
| T19 | Concluída (PR #26) |
| T20 | Concluída (PRs #27 e #28) |
| T21 | Concluída (PR #30) |
| T22 | Concluída (PR #31) |
| T23 | Concluída (PR #33) |
| T25 | Concluída (PR #36) |
| T26 | Concluída (PR #37) |
| T27 | Concluída (PR #47) |
| T28 | Concluída (PR #48) |
| T29 | Concluída (PR #49) |
| T30 | Concluída (PR #51) |
| T31 | Concluída (PR #52) |
| T32 | Em espera: o `simplejwt` ainda não suporta o Django 6.1 |
| T33 | Concluída (PR #54) |
| T24 | CA cumpridos na branch `t24-aceite`; falta o PR |
| T34 a T40 | Pendentes (depois da T24) |

## Definição de pronto (vale para todas as tarefas)

- [ ] Todos os critérios de aceite da tarefa estão cobertos por testes ou foram conferidos com um request.
- [ ] `python manage.py test` passa.
- [ ] Todo endpoint novo exige token (sem token → 401).
- [ ] Os erros de validação respondem 400 e indicam o campo inválido.

---

## E0 – Setup

### T01 – Criar o projeto Django e o app `biblioteca`
**Requisitos:** RNF01, RNF02, RNF03 · **Depende de:** nenhuma

Criar o virtualenv, o projeto Django, o app `biblioteca` e o `requirements.txt` com Django, djangorestframework, django-filter e python-dotenv (ADR 0001). O banco é o SQLite padrão.

- [x] `pip install -r requirements.txt` instala tudo sem erro.
- [x] `python manage.py check` termina sem erros.
- [x] `python manage.py runserver` sobe em `http://127.0.0.1:8000/`.
- [x] O banco configurado é SQLite (`db.sqlite3`).
- [x] O `.gitignore` inclui o virtualenv, `.env`, `db.sqlite3` e `__pycache__/`.

### T02 – Ler a `SECRET_KEY` do ambiente
**Requisitos:** RNF07 · **Depende de:** T01

- [x] `settings.py` lê a chave de `DJANGO_SECRET_KEY` (carregada do `.env` por python-dotenv).
- [x] Sem a variável, ou com ela vazia, o Django para com `ImproperlyConfigured` e uma mensagem que diz qual variável falta.
- [x] Nenhuma chave aparece no código (`grep -r "django-insecure" .` não encontra nada fora do virtualenv).
- [x] Há um `.env.example` com `DJANGO_SECRET_KEY=` e uma instrução de como gerar a chave.

### T03 – Configurar o DRF
**Requisitos:** RNF04, RNF08 · **Depende de:** T01

Em `INSTALLED_APPS`: `rest_framework`, `rest_framework.authtoken`, `django_filters` e `biblioteca.apps.BibliotecaConfig`. Em `REST_FRAMEWORK`: `TokenAuthentication`, `IsAuthenticated`, `PageNumberPagination` com `PAGE_SIZE = 20`, `DjangoFilterBackend` e `OrderingFilter`.

- [x] `python manage.py migrate` cria a tabela `authtoken_token`.
- [x] `TokenAuthentication` é a única classe de autenticação padrão.
- [x] `IsAuthenticated` é a permissão padrão.
- [x] A paginação e os backends de filtro estão configurados como padrão.
- [x] `LANGUAGE_CODE = "pt-br"` e `TIME_ZONE = "America/Fortaleza"` (RNF08).

### T04 – Endpoint para obter o token
**Requisitos:** RNF04 · **Depende de:** T03

`POST /api/token/` com `username` e `password`, usando `obtain_auth_token`.

- [x] Com credenciais válidas → 200 com `{"token": "<chave>"}`.
- [x] Duas chamadas com o mesmo usuário devolvem o mesmo token.
- [x] Com senha errada → 400.
- [x] Sem campos → 400, indicando `username` e `password`.
- [x] Os testes cobrem esses casos.

---

## E1 – Artistas

### T05 – Model `Artista`
**Requisitos:** RF01, RF02 · **Depende de:** T01

Campo `nome` (`CharField(max_length=200)`). `UniqueConstraint(Lower("nome"))`. `Meta.ordering = [Lower("nome")]` (ADR 0005).

- [x] A migração é criada e aplicada sem erro.
- [x] `str(artista)` devolve o nome.
- [x] Teste: criar "Radiohead" e depois "radiohead" direto no ORM levanta `IntegrityError`.

### T06 – CRUD de `/api/artistas/`
**Requisitos:** RF01 · **Depende de:** T03, T05

`ArtistaSerializer` (`id`, `nome`) + `ModelViewSet` registrado no router em `/api/`.

- [x] `POST /api/artistas/` → 201 com o artista criado.
- [x] `GET /api/artistas/` → 200, paginado (`count`, `next`, `previous`, `results`) e ordenado por nome.
- [x] `GET /api/artistas/<id>/` → 200.
- [x] `PUT` e `PATCH /api/artistas/<id>/` → 200 com os dados atualizados.
- [x] `DELETE /api/artistas/<id>/` de um artista sem álbuns → 204.
- [x] `GET`, `PUT` ou `DELETE` de um id inexistente → 404.

### T07 – Validar o nome do artista
**Requisitos:** RF02, RNF05 · **Depende de:** T06

O DRF não valida sozinho uma constraint com `Lower()`, então é preciso escrever `validate_nome`.

- [x] Sem `nome` → 400 com a chave `nome`.
- [x] `nome` vazio ou só com espaços → 400 com a chave `nome`.
- [x] Nome duplicado, com qualquer caixa → 400 com `{"nome": ["Já existe um artista com esse nome."]}`.
- [x] Editar um artista mantendo o próprio nome → 200.
- [x] Editar um artista para o nome de outro → 400.

### T08 – Exigir autenticação em `/api/artistas/`
**Requisitos:** RNF04 · **Depende de:** T04, T06

- [x] Sem o header `Authorization` → 401.
- [x] `Authorization: Token invalido` → 401.
- [x] Com um token válido → 200.
- [x] Os testes cobrem lista, detalhe, criação e remoção.

---

## E2 – Álbuns

### T09 – Model `Album`
**Requisitos:** RF04, RF05, RF06 · **Depende de:** T05

| Campo | Tipo |
|---|---|
| `titulo` | `CharField(max_length=200)` |
| `artista` | `ForeignKey(Artista, on_delete=PROTECT, related_name="albuns")` |
| `ano_lancamento` | `PositiveSmallIntegerField(null=True, blank=True)` |
| `genero` | `CharField(max_length=100, blank=True)` |
| `nota` | `PositiveSmallIntegerField(null=True, blank=True)` (era `DecimalField` até a T14, ADR 0010) |
| `avaliado_em` | `DateTimeField(null=True, blank=True)` |

`UniqueConstraint(Lower("titulo"), "artista")`, trocada na T13 por duas que consideram o ano (ADR 0008). `Meta.ordering = [Lower("titulo")]`, com desempate por `pk` desde a T20 (ADR 0006).

- [x] A migração é criada e aplicada sem erro.
- [x] Teste: dois álbuns "OK Computer" e "ok computer" do mesmo artista no ORM → `IntegrityError`.
- [x] Teste: o mesmo título com artistas diferentes é aceito.
- [x] Teste: apagar no ORM um artista que tem álbuns levanta `ProtectedError`.

### T10 – CRUD de `/api/albuns/`
**Requisitos:** RF04, RNF04 · **Depende de:** T03, T09

- [x] `POST`, `GET` (lista e detalhe), `PUT`, `PATCH` e `DELETE` respondem 201, 200, 200, 200 e 204.
- [x] Id inexistente → 404.
- [x] `artista` é enviado e devolvido como id.
- [x] A lista é paginada e ordenada por título.
- [x] `avaliado_em` é somente leitura: o valor enviado pelo cliente é ignorado.
- [x] Sem token → 401.

### T11 – Campos obrigatórios do álbum
**Requisitos:** RF05, RNF05 · **Depende de:** T10

- [x] Sem `titulo` → 400 com a chave `titulo`.
- [x] Sem `artista` → 400 com a chave `artista`.
- [x] `artista` com id inexistente → 400 com a chave `artista`.
- [x] Só com `titulo` e `artista` → 201, com `ano_lancamento`, `nota` e `avaliado_em` nulos e `genero` vazio.

### T12 – Validar o ano de lançamento
**Requisitos:** RF05, RNF05, RNF08 · **Depende de:** T10

- [x] `ano_lancamento = 1900` → aceito.
- [x] `ano_lancamento` igual ao ano atual → aceito.
- [x] `1899` → 400 com a chave `ano_lancamento`.
- [x] O ano atual + 1 → 400 com a chave `ano_lancamento`.
- [x] `null` ou campo ausente → aceito.
- [x] O ano atual é calculado na hora, no fuso local (`timezone.localdate().year`), não fica fixo no código. Os testes também calculam o ano.

### T13 – Título único por artista e ano
**Requisitos:** RF06, RNF05 · **Depende de:** T10, T12

Um artista pode ter álbuns homônimos de anos diferentes (ex.: os quatro primeiros do Peter Gabriel). Trocar a constraint da T09 por `UniqueConstraint(Lower("titulo"), "artista", "ano_lancamento")` e outra, sem o ano, só para álbuns com `ano_lancamento` nulo (ADR 0008). No serializer, a checagem fica em `validate`.

- [x] Mesmo título, com qualquer caixa, e mesmo ano para o mesmo artista → 400 com `{"titulo": ["Este artista já tem um álbum com esse título e ano de lançamento."]}`.
- [x] Mesmo título para o mesmo artista, em outro ano → 201.
- [x] Segundo álbum sem ano com o mesmo título → 400 com `{"titulo": ["Este artista já tem um álbum com esse título sem ano de lançamento."]}`.
- [x] Álbum sem ano quando já existe um com ano e o mesmo título → 201.
- [x] Mesmo título e ano para outro artista → 201.
- [x] Editar um álbum sem mudar o título → 200.
- [x] `PATCH` só do título, do artista ou do ano que gere conflito → 400.
- [x] As mesmas regras valem no banco (`IntegrityError` no ORM).

---

## E3 – Avaliação

### T14 – Validar a nota
**Requisitos:** RF07, RF08, RNF05 · **Depende de:** T10

A nota passa a ser um número inteiro (ADR 0010): trocar o `DecimalField` da T09 por `PositiveSmallIntegerField`.

- [x] Aceita `0`, `7` e `10`, e os devolve como número.
- [x] Aceita `null` e campo ausente ("quero ouvir").
- [x] Recusa `0.5`, `7.3`, `7.5`, `10.5`, `11`, `-1` e `"abc"` → 400 com `{"nota": ["A nota deve ser um número inteiro de 0 a 10."]}`.
- [x] A validação está no serializer ou em um validador reutilizável e é coberta por testes.

### T15 – Preencher `avaliado_em` automaticamente
**Requisitos:** RF09, RF10 · **Depende de:** T14

Os testes fixam a hora com `unittest.mock.patch` em `django.utils.timezone.now`.

- [x] Criar com nota → `avaliado_em` recebe a hora atual.
- [x] Criar sem nota → `avaliado_em` fica `null`.
- [x] Dar nota a um álbum que não tinha → `avaliado_em` recebe a hora atual.
- [x] Mudar a nota (7 → 8) → `avaliado_em` recebe a hora nova.
- [x] Reenviar a mesma nota (7 → 7) → `avaliado_em` não muda.
- [x] `PATCH` de outro campo, sem `nota` → `avaliado_em` não muda.
- [x] Mudar a nota para `null` → `avaliado_em` volta a `null`.
- [x] Só a nota atual é guardada; não existe model ou tabela de histórico (RF10).

---

## E4 – Proteção do artista

### T16 – Recusar a remoção de artista com álbuns
**Requisitos:** RF03 · **Depende de:** T06, T09

Tratar `ProtectedError` no `destroy` do `ArtistaViewSet`.

- [x] `DELETE` de um artista com álbuns → 409 com `{"detail": "Artista possui álbuns e não pode ser apagado."}`.
- [x] Depois do 409, o artista e os álbuns continuam no banco.
- [x] Depois de apagar todos os álbuns dele, o `DELETE` do artista → 204.

---

## E5 – Consulta

### T17 – Filtrar por artista (`?artista=<id>`)
**Requisitos:** RF11 · **Depende de:** T03, T10

Criar um `AlbumFilter` (django-filter) ligado ao `AlbumViewSet`.

- [x] `?artista=<id>` devolve só os álbuns desse artista.
- [x] Artista sem álbuns → lista vazia (200).
- [x] `?artista=` com id inexistente → 400.

### T18 – Lista "quero ouvir" (`?sem_nota=`)
**Requisitos:** RF12 · **Depende de:** T17

`TypedChoiceFilter(field_name="nota", lookup_expr="isnull")` com as opções `true` e `false`. O `BooleanFilter`, previsto antes, ignora valores inválidos em vez de responder 400.

- [x] `?sem_nota=true` → só os álbuns sem nota.
- [x] `?sem_nota=false` → só os álbuns com nota.
- [x] Sem o parâmetro → todos os álbuns.
- [x] Valor inválido (ex.: `?sem_nota=talvez`) → 400.

### T19 – Filtrar por gênero (`?genero=`)
**Requisitos:** RF13 · **Depende de:** T17

- [x] `?genero=rock` encontra os álbuns com gênero "Rock" e "ROCK".
- [x] `?genero=rock` não encontra "Indie Rock".
- [x] Gênero sem álbuns → lista vazia (200).

### T20 – Ordenar (`?ordering=`)
**Requisitos:** RF14 · **Depende de:** T10

`ordering_fields = ["nota", "ano_lancamento", "titulo"]`. O `AlbumOrderingFilter` ignora a caixa do título e desempata por título e `pk` (ADR 0006).

- [x] `nota`, `-nota`, `ano_lancamento`, `-ano_lancamento`, `titulo` e `-titulo` ordenam corretamente.
- [x] Em `?ordering=-nota`, os álbuns sem nota aparecem no fim.
- [x] Um campo não permitido (ex.: `?ordering=genero`) é ignorado e vale a ordem padrão por título.

### T21 – Combinar filtros e ordenação
**Requisitos:** RF11 a RF14 · **Depende de:** T17, T18, T19, T20

- [x] `?sem_nota=false&genero=rock&ordering=-nota` devolve só os álbuns de rock com nota, da maior para a menor.
- [x] `?artista=<id>&sem_nota=true` devolve só os álbuns sem nota desse artista.
- [x] Os filtros funcionam junto com a paginação (`count` reflete o filtro).

### T22 – Álbuns de um artista (`GET /api/artistas/<id>/albuns/`)
**Requisitos:** RF15 · **Depende de:** T06, T10

`@action(detail=True)` no `ArtistaViewSet`, usando o `AlbumSerializer`.

- [x] Devolve só os álbuns do artista, paginados e ordenados por título.
- [x] Artista sem álbuns → 200 com lista vazia.
- [x] Artista inexistente → 404.
- [x] Sem token → 401.

---

## E6 – Fechamento

### T23 – README
**Requisitos:** RNF03, RNF07 · **Depende de:** T04

- [x] Explica como criar o virtualenv e instalar as dependências.
- [x] Explica como definir `DJANGO_SECRET_KEY`.
- [x] Explica `migrate`, `createsuperuser` e `runserver`.
- [x] Mostra como obter o token e usá-lo, com exemplos `curl` para criar um artista, criar um álbum, dar nota e usar os filtros.

### T24 – Roteiro de aceite e cobertura dos testes
**Requisitos:** RNF06, "Como sei que funciona" · **Depende de:** T01 a T23, E7 (T25 a T31) e T33

- [x] Roteiro manual executado com sucesso (com `curl` ou pelo Swagger):
  - Cadastrar um artista e alguns álbuns dele usando um token.
  - Dar nota a um álbum; as notas 7.5, 11 e -1 são recusadas.
  - Ver a lista "quero ouvir" (`?sem_nota=true`) e os álbuns por nota (`?ordering=-nota`).
  - Ver todos os álbuns de um artista (`/api/artistas/<id>/albuns/`).
- [x] Existe pelo menos um teste para cada regra de negócio: nota (T14), unicidade (T07, T13), data de avaliação (T15), proteção do artista (T16) e regras no admin (T26, T27).
- [x] `python manage.py test` passa.

---

## E7 – Interfaces de teste (admin, API navegável e Swagger)

Fazer antes da T24: assim o roteiro de aceite também pode ser executado pelo navegador.

### T25 – Registrar `Artista` e `Album` no admin
**Requisitos:** RNF09 · **Depende de:** T05, T09

`ArtistaAdmin` com `list_display` e `search_fields`. `AlbumAdmin` com `list_display` (título, artista, ano, gênero, nota e `avaliado_em`), `list_filter`, `search_fields` por título e `artista__nome` e `readonly_fields = ["avaliado_em"]`.

- [x] Com um superusuário logado, a lista e a tela de adição dos dois models → 200.
- [x] `avaliado_em` aparece só para leitura.
- [x] Nome de artista duplicado, com outra caixa → erro no formulário com "Já existe um artista com esse nome.".
- [x] Apagar pelo admin um artista que tem álbuns é bloqueado (`PROTECT`), e o artista e os álbuns continuam no banco.
- [x] Os testes usam `TestCase` e `client.force_login`.

### T26 – Validadores reutilizáveis de nota e ano
**Requisitos:** RF05, RF07, RNF05 · **Depende de:** T12, T14, T25

Hoje as regras da nota e do ano só existem no serializer, e pelo admin daria para salvar nota 11. Criar `biblioteca/validators.py` e ligar os validadores aos campos do model; a migração não muda o banco. O serializer passa a usar os mesmos validadores, com as mesmas mensagens.

- [x] `full_clean()` com nota `11` ou `-1` → `ValidationError` na chave `nota`.
- [x] `full_clean()` com ano `1899` ou o ano atual + 1 → `ValidationError` na chave `ano_lancamento`.
- [x] O ano atual é calculado na hora, com `timezone.localdate().year`.
- [x] Os testes da API da T12 e da T14 passam sem mudança.
- [x] Nota `11` no formulário do admin → erro no campo `nota`.

### T27 – Preencher `avaliado_em` pelo admin
**Requisitos:** RF09 · **Depende de:** T15, T25

A regra da T15 vira uma função usada pelo serializer e pelo `AlbumAdmin.save_model`. Os testes fixam a hora com `mock.patch("django.utils.timezone.now")`.

- [x] Criar com nota pelo admin → `avaliado_em` recebe a hora atual.
- [x] Mudar a nota → `avaliado_em` recebe a hora nova.
- [x] Salvar sem mudar a nota → `avaliado_em` não muda.
- [x] Remover a nota → `avaliado_em` volta a `null`.
- [x] Os testes da T15 continuam passando.

### T28 – API navegável com login por sessão
**Requisitos:** RNF04, RNF09 · **Depende de:** T03, T08 (a T32 está em espera)

Adicionar `SessionAuthentication` em `REST_FRAMEWORK`, depois da `JWTAuthentication` (ou da `TokenAuthentication`, se a T32 estiver em espera), e `path("api-auth/", include("rest_framework.urls"))` em `setup/urls.py`.

- [x] Sem credencial → 401 nos endpoints existentes; os testes da T08 continuam passando.
- [x] `GET /api-auth/login/` → 200.
- [x] Logado por sessão, `GET /api/albuns/` com `Accept: text/html` → 200 em HTML.
- [x] Com `APIClient(enforce_csrf_checks=True)`, um `POST` por sessão sem CSRF → 403; com token, o CSRF não é exigido.
- [x] Uma ADR registra o login por sessão.

### T29 – Schema OpenAPI com drf-spectacular
**Requisitos:** RNF09 · **Depende de:** T22

Adicionar `drf-spectacular` com versão exata ao `requirements.txt` e ao `INSTALLED_APPS`, e `DEFAULT_SCHEMA_CLASS` em `REST_FRAMEWORK`. Em `SPECTACULAR_SETTINGS`: título, versão e `SERVE_PERMISSIONS` exigindo autenticação. O schema fica em `/api/schema/`.

- [x] `python manage.py spectacular --validate --file <arquivo temporário>` termina sem erros nem avisos.
- [x] Sem credencial → 401.
- [x] Com token → 200, com os paths de artistas, álbuns, `/api/artistas/{id}/albuns/` e `/api/token/`.
- [x] A lista de álbuns documenta os parâmetros `artista`, `sem_nota` (`true`/`false`), `genero` e `ordering`.
- [x] `/api/artistas/{id}/albuns/` aparece como lista paginada de álbuns, não de artistas.
- [x] `avaliado_em` aparece como `readOnly`.

### T30 – Swagger UI
**Requisitos:** RNF09 · **Depende de:** T28, T29

`SpectacularSwaggerView` em `/api/docs/`.

- [x] Logado por sessão → 200 em HTML.
- [x] Sem credencial → 401.
- [x] O schema declara os esquemas de segurança do token (`tokenAuth`) e da sessão (`cookieAuth`).
- [x] Conferido à mão: em "Authorize", com `Token <chave>`, o "Try it out" de `GET /api/albuns/?sem_nota=true` responde 200.

### T31 – Documentar as interfaces de teste
**Requisitos:** RNF03, RNF09 · **Depende de:** T25 a T30

- [x] O README tem uma seção "Testando pelo navegador": como entrar no admin, na API navegável (`/api-auth/login/`) e no Swagger (`/api/docs/`).
- [x] O CLAUDE.md lista as classes de autenticação globais, o `drf-spectacular` e as rotas novas.
- [x] O CHANGELOG registra a E7.

---

## E8 – Preparação para produção

Vem das issues #38 a #44 do GitHub (a #45 corresponde às T29 e T30). A T33 é feita antes da T24, e o resto vem depois dela. A T32 está em espera e não bloqueia nenhuma tarefa: entra quando o `simplejwt` suportar o Django 6.1.

### T32 – Autenticação por JWT
**Requisitos:** RNF04 · **Issue:** #40 · **Depende de:** T04, T08 e suporte do `simplejwt` ao Django 6.1

Conferir primeiro se o `djangorestframework-simplejwt` suporta o Django 6.1. Se não suportar, a tarefa espera e a T28 segue com a `TokenAuthentication`. **Conferido em 2026-12-17: em espera.** A versão 5.5.1 declara suporte até o Django 5.2, e os testes da branch principal vão até o 6.0. Se suportar: `JWTAuthentication` no lugar da `TokenAuthentication` em `REST_FRAMEWORK`, `/api/token/` passa a devolver o par de tokens, `/api/token/refresh/` renova o `access`, e o `rest_framework.authtoken` sai do `INSTALLED_APPS`.

- [ ] `POST /api/token/` com credenciais válidas → 200 com `access` e `refresh`.
- [ ] `POST /api/token/refresh/` com um `refresh` válido → 200 com um `access` novo.
- [ ] Sem token, ou com token inválido ou expirado → 401.
- [ ] `IsAuthenticated` continua sendo a permissão padrão.
- [ ] Os testes que usavam `Token <chave>` passam com `Bearer <access>`.
- [ ] Os exemplos `curl` do README usam JWT.
- [ ] Se a T29 e a T30 já estiverem feitas: o schema inclui `/api/token/refresh/` e declara `jwtAuth` no lugar de `tokenAuth`, e o "Authorize" do Swagger funciona com o `access`.
- [ ] Uma ADR registra a troca e a validade escolhida para os tokens.

### T33 – Busca por texto (`?search=`)
**Requisitos:** RF16 · **Issue:** #41 · **Depende de:** T17, T20

`SearchFilter` do DRF: `search_fields` com `titulo` e `artista__nome` nos álbuns e com `nome` nos artistas. O `AlbumViewSet` define os próprios `filter_backends`, então o `SearchFilter` precisa entrar lá também.

- [x] `/api/albuns/?search=computer` encontra "OK Computer".
- [x] `/api/albuns/?search=radiohead` encontra os álbuns do artista.
- [x] `/api/artistas/?search=radio` encontra "Radiohead".
- [x] A busca funciona junto com filtros, ordenação e paginação.
- [x] O README mostra um exemplo.

### T34 – Trocar SQLite por PostgreSQL
**Requisitos:** RNF02, RNF07, RF14 · **Issue:** #38 · **Depende de:** T24

Driver `psycopg` com versão exata no `requirements.txt` e banco configurado por variáveis do `.env`. Dois comportamentos mudam com o banco:

- No PostgreSQL, os nulos vêm primeiro na ordem decrescente: `?ordering=-nota` traria os álbuns sem nota no começo, contra a T20. Tratar no `AlbumOrderingFilter`.
- `LOWER` e a comparação sem caixa podem tratar letras acentuadas, conforme o locale do banco. Conferir e rever a ADR 0009.

Antes da troca, ver se há dados no `db.sqlite3` que precisem ser levados para o banco novo.

- [ ] `migrate` roda em um banco PostgreSQL vazio, e a API funciona nele.
- [ ] `?ordering=-nota` e `?ordering=-ano_lancamento` deixam os álbuns sem valor no fim; `nota` e `ano_lancamento` têm posição definida para os nulos e coberta por teste.
- [ ] Todos os testes passam no PostgreSQL.
- [ ] Nenhuma senha do banco aparece no código; o `.env.example` lista as variáveis.
- [ ] O README explica como configurar o banco.
- [ ] Uma ADR registra a troca, e a ADR 0009 é revista.

### T35 – Cobertura mínima de 80%
**Requisitos:** RNF10 · **Issue:** #42 · **Depende de:** T24

Configurar o `coverage`, que já está no `requirements-dev.txt`, deixando migrações e testes fora da conta.

- [ ] `coverage report` falha se a cobertura ficar abaixo de 80%.
- [ ] A cobertura atual, sem migrações e testes, é de 80% ou mais.
- [ ] As linhas sem teste foram revistas, e as importantes ganharam teste.
- [ ] O README explica como gerar o relatório.

### T36 – CI com GitHub Actions
**Requisitos:** RNF11 · **Issue:** #43 · **Depende de:** T34, T35

Workflow em `.github/workflows/` com um PostgreSQL de serviço, `ruff` e testes com cobertura. Decidir se o `ruff` também substitui o Black e atualizar a ADR 0004.

- [ ] Todo push e todo pull request rodam o workflow.
- [ ] O workflow falha se um teste, o `ruff` ou a cobertura mínima falhar.
- [ ] A `main` está verde.
- [ ] O README mostra o selo do CI.

### T37 – Docker Compose
**Requisitos:** RNF03 · **Issue:** #39 · **Depende de:** T34

`Dockerfile`, `.dockerignore` e `docker-compose.yml` com a API e o PostgreSQL. Configurações lidas do `.env` e dados em um volume.

- [ ] `docker compose up` sobe a API e o banco juntos.
- [ ] Os dados continuam lá depois de `docker compose down` e `docker compose up`.
- [ ] `python manage.py test` passa dentro do container.
- [ ] O `.env` não vai para a imagem.
- [ ] O README tem a seção "Como rodar com Docker".

### T38 – Configuração de produção
**Requisitos:** RNF03, RNF07 · **Issue:** #44 · **Depende de:** T34

`DEBUG` e `ALLOWED_HOSTS` lidos do ambiente, servidor de produção (ex.: gunicorn) e arquivos estáticos do admin.

- [ ] Sem a variável de `DEBUG`, ele fica desligado.
- [ ] Com `DEBUG` desligado, a API responde pelo servidor de produção e o admin carrega com CSS.
- [ ] `python manage.py check --deploy` foi rodado, e os avisos foram tratados ou justificados.

### T39 – Usuário de demonstração só de leitura
**Requisitos:** RF17, RNF04 · **Issue:** #44 · **Depende de:** T28

Uma permissão global recusa métodos de escrita para usuários do grupo `demonstracao`. Um comando do `manage.py` cria o grupo, o usuário e os dados de exemplo.

- [ ] Com o usuário de demonstração, `GET` nos endpoints de artistas e álbuns → 200.
- [ ] Com ele, `POST`, `PUT`, `PATCH` e `DELETE` → 403, e nada muda no banco.
- [ ] Ele consegue obter o token (e renová-lo, se a T32 já estiver feita), mas não entra no admin.
- [ ] Os outros usuários continuam podendo escrever, e sem credencial a resposta continua 401.
- [ ] Rodar o comando duas vezes não duplica dados.

### T40 – Publicar a API
**Requisitos:** RNF03, RNF07, RF17 · **Issue:** #44 · **Depende de:** T36, T38, T39

Pesquisar e escolher a hospedagem; a escolha vira uma ADR.

- [ ] A API responde em uma URL pública com HTTPS.
- [ ] `DEBUG` está desligado, e nenhum segredo está no repositório.
- [ ] O usuário de demonstração funciona na URL pública.
- [ ] O README tem o link e mostra como entrar com o usuário de demonstração.

---

## Ordem sugerida

```
E0: T01 → T02 → T03 → T04
E1: T05 → T06 → T07 → T08
E2: T09 → T10 → T11 → T12 → T13
E3: T14 → T15
E4: T16
E5: T17 → T18 → T19 → T20 → T21 → T22
E6: T23 → (E7, T33) → T24
E7: T25 → T26 → T27 → T28 → T29 → T30 → T31
E8: T33 (antes da T24), T34 → T35 → T36 → T37 → T38 → T39 → T40
    T32 em espera, até o simplejwt suportar o Django 6.1
```

## Matriz de rastreabilidade

| Requisito | Tarefas |
|---|---|
| RF01 | T05, T06 |
| RF02 | T05, T07 |
| RF03 | T09, T16 |
| RF04 | T09, T10 |
| RF05 | T09, T11, T12, T26 |
| RF06 | T09, T13 |
| RF07 | T14, T26 |
| RF08 | T14 |
| RF09 | T15, T27 |
| RF10 | T15 |
| RF11 | T17, T21 |
| RF12 | T18, T21 |
| RF13 | T19, T21 |
| RF14 | T20, T21, T34 |
| RF15 | T22 |
| RF16 | T33 |
| RF17 | T39, T40 |
| RNF01 | T01 |
| RNF02 | T01, T34 |
| RNF03 | T01, T23, T31, T37, T38, T40 |
| RNF04 | T03, T04, T08, T10, T22, T28, T32, T39 |
| RNF05 | T07, T11, T12, T13, T14, T26 |
| RNF06 | T24 (e os testes de cada tarefa) |
| RNF07 | T02, T23, T34, T38, T40 |
| RNF08 | T03, T12 |
| RNF09 | T25, T28, T29, T30, T31 |
| RNF10 | T35 |
| RNF11 | T36 |
