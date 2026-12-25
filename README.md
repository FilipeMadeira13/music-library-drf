# Biblioteca pessoal de música (API)

API REST em Django + Django REST Framework para cadastrar álbuns, dar notas e organizá-los por artista.

> Estado atual: CRUD de artistas e álbuns em `/api/`, com autenticação por token, notas de 0 a 10 e a data da avaliação.
> A lista de álbuns pode ser filtrada (artista, sem nota, gênero), ordenada e paginada, e a busca por texto (`?search=`) vale para álbuns e artistas (veja "Regras").
> Também dá para usar pelo navegador: admin do Django, API navegável e Swagger UI em `/api/docs/` (veja "Testando pelo navegador").
> Roda localmente, com SQLite.

## Requisitos

- Python 3.12+ (exigido pelo Django 6.x)

## Como rodar

```bash
# 1. Criar e ativar o ambiente virtual
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 2. Instalar as dependências
pip install -r requirements.txt
# (opcional) stubs de tipagem para o editor e coverage
pip install -r requirements-dev.txt

# 3. Criar o .env com uma DJANGO_SECRET_KEY nova
cp .env.example .env
python -c "from django.core.management.utils import get_random_secret_key as g; print(g())"
# cole a chave gerada em DJANGO_SECRET_KEY no .env

# 4. Criar o banco (SQLite)
python manage.py migrate

# 5. Criar o usuário que vai obter o token (e entrar no admin)
python manage.py createsuperuser

# 6. Subir o servidor
python manage.py runserver
```

O admin fica em http://127.0.0.1:8000/admin/. Para usar a API pelo navegador (admin, API navegável e Swagger), veja "Testando pelo navegador".

## Como usar

Todos os endpoints, menos o do token, exigem o header `Authorization: Token <chave>` ou, no navegador, o login por sessão; sem credencial, a API responde 401.

### 1. Obter o token

Use o usuário criado com `createsuperuser`. O mesmo usuário recebe sempre o mesmo token.

```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -d "username=<usuario>&password=<senha>"
# {"token":"9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b"}

# Guarde a chave numa variável para os próximos comandos
TOKEN=9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

### 2. Criar um artista

```bash
curl -X POST http://127.0.0.1:8000/api/artistas/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"nome": "Radiohead"}'
# {"id":1,"nome":"Radiohead"}
```

### 3. Criar álbuns

O artista é enviado pelo id. Só `titulo` e `artista` são obrigatórios; sem `nota`, o álbum entra na lista "quero ouvir".

```bash
curl -X POST http://127.0.0.1:8000/api/albuns/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"titulo": "OK Computer", "artista": 1, "ano_lancamento": 1997, "genero": "Rock"}'
# {"id":1,"titulo":"OK Computer","artista":1,"ano_lancamento":1997,"genero":"Rock","nota":null,"avaliado_em":null}

curl -X POST http://127.0.0.1:8000/api/albuns/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"titulo": "Kid A", "artista": 1, "ano_lancamento": 2000, "genero": "Eletrônica"}'
```

### 4. Dar nota

A nota é um inteiro de 0 a 10. `avaliado_em` é preenchido pela API quando a nota é dada ou muda; enviar `"nota": null` tira a nota e limpa a data.

```bash
curl -X PATCH http://127.0.0.1:8000/api/albuns/1/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"nota": 10}'
# {"id":1,...,"nota":10,"avaliado_em":"2026-12-10T14:30:00.123456-03:00"}

# Nota inválida responde 400 indicando o campo
curl -X PATCH http://127.0.0.1:8000/api/albuns/1/ \
  -H "Authorization: Token $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"nota": 7.5}'
# {"nota":["A nota deve ser um número inteiro de 0 a 10."]}
```

### 5. Consultar

```bash
# Lista "quero ouvir": álbuns sem nota
curl "http://127.0.0.1:8000/api/albuns/?sem_nota=true" -H "Authorization: Token $TOKEN"

# Álbuns por nota, da maior para a menor (os sem nota ficam no fim)
curl "http://127.0.0.1:8000/api/albuns/?ordering=-nota" -H "Authorization: Token $TOKEN"

# Filtros combinados: álbuns de rock com nota, do mais novo para o mais antigo
curl "http://127.0.0.1:8000/api/albuns/?genero=rock&sem_nota=false&ordering=-ano_lancamento" \
  -H "Authorization: Token $TOKEN"

# Busca por parte do título ou do nome do artista (combina com os filtros e a ordenação)
curl "http://127.0.0.1:8000/api/albuns/?search=radiohead" -H "Authorization: Token $TOKEN"

# Busca de artistas por parte do nome
curl "http://127.0.0.1:8000/api/artistas/?search=radio" -H "Authorization: Token $TOKEN"

# Todos os álbuns de um artista, por título
curl http://127.0.0.1:8000/api/artistas/1/albuns/ -H "Authorization: Token $TOKEN"
```

As listas são paginadas de 20 em 20: a resposta traz `count`, `next`, `previous` e `results`, e `?page=2` pede a página seguinte.

### Regras

Endpoints disponíveis: `/api/artistas/` e `/api/albuns/` (listar, criar, ver, editar e apagar) e `/api/artistas/<id>/albuns/` (só listar). Nome de artista vazio ou já usado por outro artista, com qualquer caixa, responde 400. Ano de lançamento antes de 1900 ou depois do ano atual também, assim como nota que não seja um número inteiro de 0 a 10. O mesmo artista pode repetir um título em anos diferentes; repetir título e ano, ou ter dois álbuns sem ano com o mesmo título, responde 400. Apagar um artista que tem álbuns responde 409. `/api/albuns/?artista=<id>` lista só os álbuns desse artista; um id inexistente responde 400. `/api/albuns/?sem_nota=true` lista os álbuns sem nota ("quero ouvir") e `?sem_nota=false`, os com nota; outro valor responde 400. `/api/albuns/?genero=rock` lista os álbuns com esse gênero exato, sem diferenciar maiúsculas ("Indie Rock" fica de fora). `/api/albuns/?search=radiohead` busca o texto em qualquer parte do título ou do nome do artista, e `/api/artistas/?search=radio`, no nome do artista, sem diferenciar maiúsculas. `/api/albuns/?ordering=-nota` ordena da maior nota para a menor, com os álbuns sem nota no fim; também vale `ano_lancamento` e `titulo`, com ou sem `-`, e outro campo é ignorado. O título é ordenado sem diferenciar maiúsculas, e os empates saem por título.

## Testando pelo navegador

Com o servidor rodando, dá para usar a API sem `curl`, por três páginas. Todas usam o usuário criado com `createsuperuser`.

### Admin do Django: `/admin/`

Abra http://127.0.0.1:8000/admin/ e entre com usuário e senha. Só entra quem é da equipe (`is_staff`), e o `createsuperuser` já cria o usuário assim. Lá dá para listar, buscar, criar, editar e apagar artistas e álbuns, com as mesmas regras da API: nota inteira de 0 a 10, ano entre 1900 e o ano atual, nome de artista único, e `avaliado_em` preenchido sozinho quando a nota é dada ou muda.

### API navegável: `/api/`

Abra http://127.0.0.1:8000/api/ e clique em **Log in**, no canto superior direito. Depois do login, cada endpoint abre como uma página HTML, com os dados, os filtros e um formulário para criar ou editar (o formulário de escrita envia o token de CSRF sozinho).

> **Login direto pela URL:** abrir http://127.0.0.1:8000/api-auth/login/ sem `?next=` leva, depois do login, a `/accounts/profile/`, que responde 404. É o endereço padrão do Django para depois do login, e o projeto não tem nada nele. O login funcionou: basta voltar para `/api/`. Para evitar o 404, entre pelo link **Log in** (ele já leva o `?next=`) ou use http://127.0.0.1:8000/api-auth/login/?next=/api/.

### Swagger UI: `/api/docs/`

A documentação interativa da API, gerada do schema OpenAPI (`/api/schema/`). As duas páginas também exigem login: sem credencial, respondem 401.

1. Entre por sessão em http://127.0.0.1:8000/api-auth/login/?next=/api/docs/. Depois do login, o Swagger abre direto.
2. Clique em **Authorize** e, em `tokenAuth`, digite `Token <chave>`, com o prefixo `Token` e um espaço (a chave vem de `POST /api/token/`, veja "Como usar"). Clique em **Authorize** e feche a janela.
3. Abra `GET /api/albuns/`, clique em **Try it out**, preencha `sem_nota` com `true` e clique em **Execute**. A resposta deve ser 200, com a lista "quero ouvir".

O `curl` que aparece acima da resposta mostra o header `Authorization: Token ...`: é o token, e não a sessão, que autentica o request. O Swagger UI carrega o JavaScript e o CSS de um CDN, então a página precisa de internet para abrir.

## Testes

```bash
python manage.py test                             # todos
python manage.py test biblioteca.tests.test_api   # um arquivo só
```

## Estrutura

| Caminho | Conteúdo |
|---|---|
| `setup/` | Configuração do projeto Django (settings, urls, wsgi/asgi) |
| `biblioteca/` | App com os modelos e a API |
| `biblioteca/tests/` | Testes, um arquivo por assunto (models, login, sessão, schema, API, paginação, admin) |
| `docs/REQUIREMENTS.md` | Requisitos funcionais |
| `docs/BACKLOG.md` | Tarefas, decisões e critérios de aceite |
| `docs/decisoes/` | Registros de decisões de arquitetura |
| `CHANGELOG.md` | Mudanças por tarefa |
| `CLAUDE.md` | Instruções para o Claude Code |
| `.claude/skills/` | Skills do Claude Code: `/iniciar-sessao`, `/encerrar-sessao` e `/sincronizar-docs` |
