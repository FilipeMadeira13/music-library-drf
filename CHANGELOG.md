# Changelog

Mudanças relevantes do projeto, da mais recente para a mais antiga.
Formato baseado em [Keep a Changelog](https://keepachangelog.com/pt-BR/1.1.0/). Como o projeto não tem versões, cada bloco corresponde a uma tarefa do [backlog](docs/BACKLOG.md).

## [Não lançado]

Mudanças fora de uma tarefa do backlog.

### Adicionado
- Docs: épico E7 no BACKLOG (T25 a T31: admin, API navegável com login por sessão, schema OpenAPI e Swagger UI), o requisito RNF09 e as decisões "Login no navegador", "Documentação OpenAPI" e "Regras no admin". A T24 passa a vir depois da E7 (PR #34).
- Docs: épico E8 no BACKLOG (T32 a T40: JWT, busca, PostgreSQL, cobertura mínima, CI, Docker, configuração de produção, usuário de demonstração e publicação), a partir das issues #38 a #44. Requisitos novos RF16, RF17, RNF10 e RNF11; RNF02, RNF03, RNF04 e RNF07 revistos; o deploy sai de "Fora do escopo".
- Docs: ADR 0011, validadores de nota e ano no model: por que a nota usa `Min/MaxValueValidator` e o ano uma função, e o que o `ModelSerializer` herda deles (T26). A ADR 0010 passa a apontar para ela.
- Docs: seção "Modo de trabalho" no CLAUDE.md: o Claude dá dicas e revisa em vez de escrever a solução, e só escreve código completo quando o usuário pede "pode escrever".

### Alterado
- Rotas: `biblioteca/urls.py` passa `basename` explícito no `router.register` (`"artista"` e `"album"`). Os nomes das rotas (`artista-list`, `album-detail`) não mudam. CLAUDE.md registra o padrão (PR #29).
- Docs: progresso.md ganha a sessão de 2026-12-10 (T22, T23 e E7). Este CHANGELOG move para os blocos das tarefas as entradas que tinham ficado em "Não lançado" (ADRs 0007 e 0009, pacote de testes, docs da T06 e da T10).
- Docs: o CLAUDE.md passa a ter, em "Convenções", que o schema exige autenticação (`SERVE_PERMISSIONS`) e que uma view com resposta diferente do `serializer_class` precisa de `extend_schema` e de teste em `test_schema.py` (ADR 0013). Em "Testes", inclui os testes por sessão e os do admin (`TestCase` com `force_login`).
- Docs: o "Estado atual" do README cita o admin (T25) e as regras de nota, ano e nome único aplicadas nele (T26); em "Regras de negócio", o CLAUDE.md diz que nota e ano ficam em `biblioteca/validators.py` e não devem ser repetidos no serializer (ADR 0011).
- Docs: o status da T30 no BACKLOG cita o PR #51, e a linha do admin em "Como rodar", no README, remete à seção "Testando pelo navegador" (`/sincronizar-docs`).

## T24 – Roteiro de aceite e cobertura dos testes – 2026-12-31

### Adicionado
- T24: testes do admin em `test_admin.py`: ano de lançamento inválido (1899 e o ano que vem) e álbum duplicado com outra caixa mostram o erro no formulário.
- T24: o progresso.md registra o resultado do roteiro manual de aceite e uma tabela com os testes de cada regra de negócio.

## T33 – Busca por texto – 2026-12-25

### Adicionado
- T33: `?search=` em `/api/albuns/` (por parte do título ou do nome do artista) e em `/api/artistas/` (por parte do nome), com o `SearchFilter` do DRF. Funciona junto com os filtros, a ordenação e a paginação.
- T33: testes `BuscaAlbumTests` e `BuscaArtistaTests` em `test_api.py`.
- T33: exemplos de busca no README, que também cita o `?search=` em "Estado atual" e em "Regras".

### Alterado
- T33: o `SearchFilter` entra em `DEFAULT_FILTER_BACKENDS` e nos `filter_backends` do `AlbumViewSet`, que não usa a lista global. O CLAUDE.md registra os dois lugares.

## T31 – Documentar as interfaces de teste – 2026-12-19

Fecha o épico E7 (interfaces de teste: T25 a T31). Agora a API pode ser usada pelo navegador de três formas, todas com o usuário do `createsuperuser`: o admin do Django em `/admin/` (T25 a T27), a API navegável com login por sessão em `/api-auth/` (T28) e o Swagger UI em `/api/docs/`, gerado do schema OpenAPI em `/api/schema/` (T29 e T30). A autenticação global passa a ser `TokenAuthentication` e depois `SessionAuthentication`, e sem credencial a resposta continua 401.

### Adicionado
- T31: seção "Testando pelo navegador" no README, com o admin, a API navegável e o Swagger (inclusive o "Authorize" com `Token <chave>` e um "Try it out").
- T31: o README explica que o login em `/api-auth/login/` sem `?next=` termina em 404 (`/accounts/profile/`) e como evitar. O `LOGIN_REDIRECT_URL` não foi definido: a T31 só documenta.

### Alterado
- T31: em "Estrutura", o CLAUDE.md cita o Swagger em `/api/docs/`, o admin em `/admin/` e os nomes das rotas `schema` e `swagger_ui`. No README, o "Estado atual" cita o Swagger.

## T30 – Swagger UI – 2026-12-18

### Adicionado
- T30: Swagger UI em `/api/docs/` (`SpectacularSwaggerView`, rota `swagger_ui`), ligado ao schema de `/api/schema/`. Como o schema, exige autenticação (`SERVE_PERMISSIONS`): sem credencial, responde 401.
- T30: teste `SwaggerUITests` em `test_sessao.py` (200 em HTML com sessão, 401 sem credencial) e teste dos esquemas de segurança `tokenAuth` e `cookieAuth` em `test_schema.py`.
- T30: conferido à mão o "Authorize" com `Token <chave>` e o "Try it out" de `GET /api/albuns/?sem_nota=true` (200).

## T29 – Schema OpenAPI – 2026-12-17

### Adicionado
- T29: `drf-spectacular` 0.30.0 e suas dependências no `requirements.txt`, e o schema OpenAPI em `/api/schema/` (YAML, ou JSON com `?format=json`), que exige autenticação. O pacote declara suporte até o Django 6.0; no 6.1, o schema foi validado pelos testes.
- T29: `extend_schema` nas views, só para a documentação: `/api/artistas/{id}/albuns/` aparece como lista paginada de álbuns, `sem_nota` como texto (`true` ou `false`) e `ordering` com os campos aceitos.
- T29: testes `ComandoSpectacularTests` (falha com qualquer aviso) e `SchemaApiTests` em `test_schema.py`.
- T29: ADR 0013, por que usar o `drf-spectacular` no Django 6.1 sem suporte declarado.

## T28 – API navegável com login por sessão – 2026-12-17

### Adicionado
- T28: `SessionAuthentication` como segunda classe global, depois da `TokenAuthentication`, e login e logout em `/api-auth/`. Sem credencial, a resposta continua 401; a escrita por sessão exige CSRF.
- T28: testes `LoginPorSessaoTests` e `CsrfTests` em `test_sessao.py`.
- T28: ADR 0012, login por sessão na API navegável.

### Alterado
- T28: a T32 (JWT) fica em espera, porque o `djangorestframework-simplejwt` 5.5.1 ainda não suporta o Django 6.1. A T28 foi feita com a `TokenAuthentication`, como o BACKLOG previa.
- Docs: no BACKLOG, a T32 deixa de bloquear a T24 e a T39, e os critérios da T29 e da T30 passam a citar a `TokenAuthentication`. A T32 ganha um critério para atualizar o schema e o Swagger.

## T27 – `avaliado_em` pelo admin – 2026-12-17

### Adicionado
- T27: `biblioteca/avaliacao.py` com `calcular_avaliado_em`, a regra da T15 em uma função só. `AlbumAdmin.save_model` a usa: dar ou mudar a nota pelo admin grava a hora, salvar sem mudar a nota mantém a data e remover a nota a limpa.
- T27: testes `AvaliadoEmAdminTests` em `test_admin.py`.

### Alterado
- T27: `create` e `update` do `AlbumSerializer` passam a usar `calcular_avaliado_em`. As respostas da API não mudam.

## T26 – Validadores reutilizáveis de nota e ano – 2026-12-12

### Adicionado
- T26: `biblioteca/validators.py` com `VALIDADORES_NOTA` (`MinValueValidator(0)` e `MaxValueValidator(10)` com a mensagem `ERRO_NOTA`) e `validar_ano_lancamento` (de 1900 ao ano atual, por `timezone.localdate().year`).
- T26: testes `AlbumValidadoresTests` em `test_models.py` (`full_clean()` com nota 11 e -1, anos 1899 e atual + 1, e o ano atual calculado na hora) e, em `test_admin.py`, nota 11 no formulário do admin → erro no campo `nota`.

### Alterado
- T26: os campos `nota` e `ano_lancamento` do `Album` passam a ter esses validadores, então o admin e o `full_clean()` também recusam valores inválidos. Migração `0007` só altera o estado dos campos (`sqlmigrate` sem SQL).
- T26: o `AlbumSerializer` deixa de ter `validate_ano_lancamento` e os limites `min_value`/`max_value` fixos da nota: o `ModelSerializer` gera os dois a partir dos validadores do model. As mensagens e as respostas da API não mudam.

## T25 – `Artista` e `Album` no admin – 2026-12-11

### Adicionado
- T25: `ArtistaAdmin` (lista e busca por nome) e `AlbumAdmin` (lista com título, artista, ano, gênero, nota e `avaliado_em`; filtros por gênero, nota e artista; busca por título e `artista__nome`; `avaliado_em` só para leitura) em `biblioteca/admin.py`.
- T25: testes `AdminTests` em `test_admin.py`: lista e adição → 200, busca pelo artista, `avaliado_em` fora do formulário, nome duplicado em outra caixa → erro "Já existe um artista com esse nome." (vem da `violation_error_message` da constraint) e apagar artista com álbuns bloqueado pelo `PROTECT`.

## T23 – README – 2026-12-10

### Alterado
- T23: a seção "Como usar" do README passa a ser um passo a passo com `curl`: obter o token, criar artista e álbuns, dar nota (e a resposta 400 de uma nota inválida), filtros, ordenação, filtros combinados, `/api/artistas/<id>/albuns/` e paginação. Os exemplos e as respostas mostradas foram conferidos contra o `manage.py testserver`.
- T23: `createsuperuser` deixa de aparecer como opcional, já que é ele que cria o usuário do token; "Estado atual" e "Endpoints disponíveis" citam `/api/artistas/<id>/albuns/`.

## T22 – Álbuns de um artista – 2026-12-10

### Adicionado
- T22: `GET /api/artistas/<id>/albuns/`, uma `@action(detail=True)` no `ArtistaViewSet` (rota `artista-albuns`) que devolve os álbuns do artista com o `AlbumSerializer`, na paginação global e na ordem padrão por título. Artista inexistente → 404; sem token → 401.
- T22: testes `AlbunsDoArtistaTests` em `test_api.py`.

## T21 – Combinar filtros e ordenação – 2026-12-09

### Adicionado
- T21: testes `FiltrosCombinadosAlbumTests` em `test_api.py`: `?sem_nota=`, `?genero=`, `?artista=` e `?ordering=` funcionam juntos, o `count` da paginação conta só os álbuns filtrados e o link `next` mantém filtros e ordenação. Não foi preciso mudar código: o `AlbumFilter` e o `AlbumOrderingFilter` já atuam em sequência sobre o mesmo queryset.

## T20 – Ordenar – 2026-12-08

### Adicionado
- T20: `AlbumViewSet.ordering_fields`: `GET /api/albuns/?ordering=` aceita `nota`, `ano_lancamento` e `titulo`, com `-` na frente para a ordem decrescente. Em `-nota`, os álbuns sem nota ficam no fim.
- T20: `AlbumOrderingFilter` (`biblioteca/filters.py`): `?ordering=titulo` ignora a caixa, e os empates saem por título e `pk`, para a paginação não repetir nem pular álbuns (ADR 0006).
- T20: testes `OrdenacaoAlbumTests` em `test_api.py`.

### Alterado
- T20: `?ordering=` com outro campo (ex.: `genero`) passa a ser ignorado, e vale a ordem por título. Antes, o DRF aceitava qualquer campo do serializer.
- T20: a ordem padrão dos álbuns desempata títulos iguais por `pk` (migração `0006_alter_album_options`).

## T19 – Filtrar por gênero – 2026-12-08

### Adicionado
- T19: `AlbumFilter.genero`: `GET /api/albuns/?genero=rock` devolve os álbuns com gênero igual, sem diferenciar maiúsculas ("Rock" e "ROCK", mas não "Indie Rock").
- T19: testes `FiltroGeneroAlbumTests` em `test_api.py`.

## T18 – Lista "quero ouvir" – 2026-12-08

### Adicionado
- T18: `AlbumFilter.sem_nota`: `GET /api/albuns/?sem_nota=true` devolve só os álbuns sem nota, e `?sem_nota=false`, só os com nota. Qualquer outro valor → 400 na chave `sem_nota`.
- T18: testes `FiltroSemNotaAlbumTests` em `test_api.py`.

### Alterado
- Docs: a T18 do BACKLOG cita `TypedChoiceFilter` em vez de `BooleanFilter`, que ignora valores inválidos.

## T17 – Filtrar por artista – 2026-12-08

### Adicionado
- T17: `AlbumFilter` (`biblioteca/filters.py`), ligado ao `AlbumViewSet`: `GET /api/albuns/?artista=<id>` devolve só os álbuns do artista; id inexistente → 400 na chave `artista`.
- T17: testes `FiltroArtistaAlbumTests` em `test_api.py`.

## T16 – Recusar a remoção de artista com álbuns – 2026-12-08

### Adicionado
- T16: `ArtistaViewSet.destroy` trata o `ProtectedError`: `DELETE` de artista com álbuns → 409 com `{"detail": "Artista possui álbuns e não pode ser apagado."}`. Antes, respondia 500.
- T16: testes `ProtecaoArtistaTests` em `test_api.py`.

## T15 – Preencher `avaliado_em` – 2026-12-08

### Adicionado
- T15: `AlbumSerializer.create` e `update` gravam a hora em `avaliado_em` quando a nota é dada ou muda de valor, e voltam o campo a `null` quando a nota é removida. Reenviar a mesma nota ou editar outro campo não altera a hora.
- T15: testes `AvaliadoEmAlbumTests` em `test_api.py`.

## T14 – Validar a nota – 2026-12-08

### Adicionado
- T14: `AlbumSerializer` recusa nota que não seja um número inteiro de 0 a 10 → 400 com `{"nota": ["A nota deve ser um número inteiro de 0 a 10."]}`; `null` ou ausente é aceito.
- T14: testes `NotaAlbumTests` em `test_api.py`.
- ADR 0010: nota inteira de 0 a 10 (substitui a ADR 0007).

### Alterado
- T14: a nota não aceita mais passos de 0.5. `Album.nota` passa de `DecimalField` a `PositiveSmallIntegerField` (migração `0005_alter_album_nota`) e sai como número no JSON (`7`), não mais como texto.
- Docs: RF07, BACKLOG (decisões, T09, T14, T15 e T24), CLAUDE.md e README com a regra nova.

## T13 – Título único por artista e ano – 2026-12-07

### Adicionado
- T13: `AlbumSerializer.validate`: título repetido (com qualquer caixa) no mesmo artista e ano, ou em dois álbuns sem ano → 400 na chave `titulo`. Antes, título repetido respondia 500.
- T13: testes `TituloUnicoAlbumTests` em `test_api.py` e dois testes novos em `AlbumModelTests`.
- ADR 0008: título único por artista e ano.
- ADR 0009: a caixa só é ignorada em letras sem acento (limite do SQLite, aceito).

### Alterado
- T13: o mesmo artista pode ter álbuns homônimos de anos diferentes. A constraint `album_titulo_unico_por_artista` dá lugar a `album_titulo_ano_unico_por_artista` e `album_titulo_sem_ano_unico_por_artista` (migração `0004_album_titulo_unico_com_ano`).
- Docs: RF06, BACKLOG (decisões, T09 e T13), CLAUDE.md e README com a regra nova.

## T12 – Validar o ano de lançamento – 2026-12-07

### Adicionado
- T12: `AlbumSerializer.validate_ano_lancamento`: ano antes de 1900 ou depois do ano atual (no fuso local) → 400 com `{"ano_lancamento": ["O ano de lançamento deve estar entre 1900 e <ano atual>."]}`; `null` ou ausente é aceito.
- T12: testes `AnoLancamentoAlbumTests` em `test_api.py`: limites (1899, 1900, ano atual e ano atual + 1), ano nulo e ausente, edição com ano inválido e a virada do ano à meia-noite de Fortaleza.

### Alterado
- Docs: README cita a validação do ano.

## T11 – Campos obrigatórios do álbum – 2026-12-07

### Adicionado
- T11: testes `CamposObrigatoriosAlbumTests` em `test_api.py`: sem `titulo` → 400 em `titulo`; sem `artista` ou com id inexistente → 400 em `artista`; só com `titulo` e `artista` → 201, com `ano_lancamento`, `nota` e `avaliado_em` nulos e `genero` vazio. Nenhuma mudança de código: o `ModelSerializer` tira essas regras do model.

## T10 – CRUD de `/api/albuns/` – 2026-12-05

### Adicionado
- T10: `AlbumSerializer` (`artista` como id, `avaliado_em` somente leitura) e `AlbumViewSet` registrado no router em `/api/albuns/`.
- T10: testes `AlbumApiTests` em `test_api.py`: POST, GET (lista e detalhe), PUT, PATCH e DELETE → 201, 200, 200, 200 e 204; id inexistente → 404; `artista` entra e sai como id; lista paginada e ordenada por título sem diferenciar caixa; `avaliado_em` enviado pelo cliente é ignorado.
- T10: testes `AutenticacaoAlbumTests` em `test_api.py`: sem token, lista, detalhe, criação, PUT, PATCH e remoção → 401, sem mudar nada no banco.
- ADR 0007: `nota` sai como texto no JSON (`"7.5"`), padrão do DRF mantido. Substituída pela ADR 0010 na T14.

### Alterado
- Docs: README ("Estado atual" e "Endpoints disponíveis") cita o CRUD de `/api/albuns/`; "Status" do BACKLOG com a T10 concluída (PR #15) e a T11 como próxima.

## T09 – Model `Album` – 2026-12-05

### Adicionado
- T09: model `Album` (`titulo`, `artista` com `on_delete=PROTECT` e `related_name="albuns"`, `ano_lancamento`, `genero`, `nota`, `avaliado_em`), com `UniqueConstraint(Lower("titulo"), "artista")` e ordem padrão `Lower("titulo")`; migração `0003_album`.
- T09: testes `AlbumModelTests` em `test_models.py`: título repetido em outra caixa no mesmo artista → `IntegrityError`; mesmo título com outro artista é aceito; apagar artista com álbuns → `ProtectedError`; `str(album)` devolve o título.
- ADR 0006: ordem dos álbuns sem diferenciar caixa.

### Alterado
- Docs: a T09 do BACKLOG cita `Meta.ordering = [Lower("titulo")]` (antes `["titulo"]`).
- Docs: README cita o model `Album` no "Estado atual".

## T08 – Exigir autenticação em `/api/artistas/` – 2026-12-05

### Adicionado
- T08: testes `AutenticacaoArtistaTests` em `test_api.py`: lista, detalhe, criação e remoção de artistas sem o header `Authorization` ou com `Token invalido` → 401 (com `WWW-Authenticate: Token`, sem criar nem apagar nada); com token válido → 200, 200, 201 e 204. Nenhuma mudança de código: a proteção vem da configuração global do DRF (T03).

## T07 – Validar o nome do artista – 2026-12-05

### Adicionado
- T07: `ArtistaSerializer.validate_nome` recusa nome repetido sem diferenciar caixa (`nome__iexact`), excluindo a própria instância na edição, com a mensagem `"Já existe um artista com esse nome."`.
- T07: testes `ValidacaoNomeArtistaTests` em `test_api.py`: sem `nome`, nome vazio ou só com espaços, duplicado em várias caixas (inclusive com espaços em volta), `PUT`/`PATCH` mantendo o próprio nome ou só mudando a caixa dele → 200, e `PUT`/`PATCH` para o nome de outro artista → 400.

### Alterado
- Docs: progresso.md com a sessão de 2026-12-05 (T07 no PR #11, T08 como próxima).
- Docs: "Status" do BACKLOG com a T07 concluída e a T08 como próxima; README cita a validação do nome do artista no "Estado atual" e em "Como usar".

### Corrigido
- Nome repetido com outra caixa via API respondia 500 (`IntegrityError`); agora responde 400 no campo `nome`.

## T06 – CRUD de `/api/artistas/` – 2026-12-03

### Adicionado
- T06: `ArtistaSerializer` (`id`, `nome`) em `biblioteca/serializers.py`, `ArtistaViewSet` (`ModelViewSet`) em `biblioteca/views.py` e `DefaultRouter` com `artistas` em `biblioteca/urls.py`, incluído sob `/api/` em `setup/urls.py`.
- T06: testes `ArtistaApiTests` (`POST` → 201, `GET` do detalhe → 200, `PATCH` → 200, `DELETE` → 204 e depois `GET` → 404) e `PaginacaoArtistaTests` (lista com `count`, `next`, `previous` e `results`).
- T06: testes para o corpo devolvido pelo `POST`, `PUT` → 200, `GET`/`PUT`/`DELETE` de id inexistente → 404, lista ordenada por nome e paginação (25 artistas: 20 na primeira página, 5 na segunda). Os testes passam a montar a URL do detalhe com `reverse("artista-detail")` em vez do id fixo `1`.
- `coverage==7.18.0` no `requirements-dev.txt` (ferramenta só de desenvolvimento, ADR 0003).
- `docs/decisoes/0004-formatacao-com-black.md` (aceito): Black com a configuração padrão, aplicado só pela extensão do VS Code ao salvar, sem o `black` nas dependências.
- `docs/decisoes/0005-ordem-dos-artistas-sem-caixa.md` (aceito): ordem padrão dos artistas por `Lower("nome")`.

### Alterado
- Testes do model renomeados de `ArtistaTests` para `ArtistaModelTests`.
- `Artista.Meta.ordering` de `["nome"]` para `[Lower("nome")]` (ADR 0005): a lista de artistas ignora maiúsculas e minúsculas. Migração `biblioteca/migrations/0002_alter_artista_options.py` (só muda as opções do `Meta`); `test_lista_ordenada_por_nome` passa a incluir "beatles" em minúscula para cobrir essa ordem.
- ADR 0005 registra a limitação de `?ordering=nome`, que volta a diferenciar maiúsculas.
- Formatação de `setup/` e `biblioteca/` com o Black (aspas duplas, quebra de linhas longas, newline no fim do arquivo), sem mudar o comportamento; inclui a migração `0002` e a linha em branco extra no fim de `biblioteca/admin.py`.
- Docs: "Status" do BACKLOG (T05 concluída no PR #7; T06 com commit, falta o PR) e CA da T06 marcados; "Estado atual" do README cita o CRUD de `/api/artistas/` e a instalação opcional inclui o `coverage`; CLAUDE.md aponta o router em `biblioteca/urls.py`, proíbe `pip freeze` no `requirements.txt` e registra o Black (ADR 0004).
- Docs: BACKLOG (T05 e "Ordem padrão") passa a citar `Lower("nome")` (ADR 0005); README ganha a seção "Como usar" (token e `/api/artistas/`).
- Docs: progresso.md com a sessão de 2026-12-03; "Status" do BACKLOG com a T06 concluída (PR #8) e a T07 como próxima (PR #9).
- Testes: `biblioteca/tests.py` vira o pacote `biblioteca/tests/`, com um arquivo por assunto: `test_models.py` (`ArtistaModelTests`), `test_login.py` (`LoginTests`), `test_api.py` (`ArtistaApiTests`) e `test_paginacao.py` (`PaginacaoArtistaTests`). Os 19 testes não mudaram (PR #10).
- CLAUDE.md: a seção "Testes" descreve o pacote `biblioteca/tests/`, e os comandos mostram como rodar um arquivo (`biblioteca.tests.test_api`) ou uma classe (`biblioteca.tests.test_api.ArtistaApiTests`).
- README: a tabela "Estrutura" mostra `biblioteca/tests/`, e a seção "Testes" mostra como rodar um arquivo só.

### Corrigido
- `requirements.txt` volta a ter só as dependências da API: os stubs de tipagem e o `coverage`, puxados por um `pip freeze` acidental, saem dele (ADR 0003).

### Removido
- Comentários padrão do `startapp` em `biblioteca/admin.py` e `biblioteca/views.py`, e o import de `render` em `biblioteca/views.py`.

## T05 – Model `Artista` – 2026-12-03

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
