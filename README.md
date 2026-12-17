# Biblioteca pessoal de música (API)

API REST em Django + Django REST Framework para cadastrar álbuns, dar notas e organizá-los por artista.

> Estado atual: DRF configurado (autenticação por token, paginação, filtros; `pt-br`, fuso `America/Fortaleza`), endpoint `POST /api/token/` para obter o token, CRUD de `/api/artistas/` (nome obrigatório e único sem diferenciar maiúsculas; artista com álbuns não pode ser apagado) e CRUD de `/api/albuns/` (artista enviado como id; ano de lançamento entre 1900 e o ano atual; título único por artista e ano; nota inteira de 0 a 10, opcional; `avaliado_em` somente leitura, preenchido quando a nota é dada ou muda). A lista de álbuns pode ser filtrada por artista (`?artista=<id>`), por ter ou não nota (`?sem_nota=true` ou `false`) e por gênero (`?genero=rock`), e ordenada por nota, ano ou título (`?ordering=-nota`). `/api/artistas/<id>/albuns/` lista os álbuns de um artista. O admin do Django (`/admin/`) lista, busca e edita artistas e álbuns, com as mesmas regras de nota, ano, nome único e `avaliado_em` da API. A API também abre no navegador (API navegável), com login por sessão em `/api-auth/login/`. O schema OpenAPI fica em `/api/schema/` e também exige autenticação.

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

O admin fica em http://127.0.0.1:8000/admin/.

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

# Todos os álbuns de um artista, por título
curl http://127.0.0.1:8000/api/artistas/1/albuns/ -H "Authorization: Token $TOKEN"
```

As listas são paginadas de 20 em 20: a resposta traz `count`, `next`, `previous` e `results`, e `?page=2` pede a página seguinte.

### Regras

Endpoints disponíveis: `/api/artistas/` e `/api/albuns/` (listar, criar, ver, editar e apagar) e `/api/artistas/<id>/albuns/` (só listar). Nome de artista vazio ou já usado por outro artista, com qualquer caixa, responde 400. Ano de lançamento antes de 1900 ou depois do ano atual também, assim como nota que não seja um número inteiro de 0 a 10. O mesmo artista pode repetir um título em anos diferentes; repetir título e ano, ou ter dois álbuns sem ano com o mesmo título, responde 400. Apagar um artista que tem álbuns responde 409. `/api/albuns/?artista=<id>` lista só os álbuns desse artista; um id inexistente responde 400. `/api/albuns/?sem_nota=true` lista os álbuns sem nota ("quero ouvir") e `?sem_nota=false`, os com nota; outro valor responde 400. `/api/albuns/?genero=rock` lista os álbuns com esse gênero exato, sem diferenciar maiúsculas ("Indie Rock" fica de fora). `/api/albuns/?ordering=-nota` ordena da maior nota para a menor, com os álbuns sem nota no fim; também vale `ano_lancamento` e `titulo`, com ou sem `-`, e outro campo é ignorado. O título é ordenado sem diferenciar maiúsculas, e os empates saem por título.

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
