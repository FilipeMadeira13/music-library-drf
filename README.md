# Biblioteca pessoal de música (API)

API REST em Django + Django REST Framework para cadastrar álbuns, dar notas e organizá-los por artista.

> Estado atual: DRF configurado (autenticação por token, paginação, filtros; `pt-br`, fuso `America/Fortaleza`), endpoint `POST /api/token/` para obter o token, CRUD de `/api/artistas/` (nome obrigatório e único sem diferenciar maiúsculas; artista com álbuns não pode ser apagado) e CRUD de `/api/albuns/` (artista enviado como id; ano de lançamento entre 1900 e o ano atual; título único por artista e ano; nota inteira de 0 a 10, opcional; `avaliado_em` somente leitura, preenchido quando a nota é dada ou muda). A lista de álbuns pode ser filtrada por artista (`?artista=<id>`), por ter ou não nota (`?sem_nota=true` ou `false`) e por gênero (`?genero=rock`), e ordenada por nota, ano ou título (`?ordering=-nota`).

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

# 5. (Opcional) Criar um usuário para o admin
python manage.py createsuperuser

# 6. Subir o servidor
python manage.py runserver
```

O admin fica em http://127.0.0.1:8000/admin/.

## Como usar

```bash
# Obter o token (usuário criado com createsuperuser)
curl -X POST http://127.0.0.1:8000/api/token/ -d "username=<usuario>&password=<senha>"

# Chamar a API com o token
curl http://127.0.0.1:8000/api/artistas/ -H "Authorization: Token <chave>"
```

Endpoints disponíveis: `/api/artistas/` e `/api/albuns/` (listar, criar, ver, editar e apagar). Nome de artista vazio ou já usado por outro artista, com qualquer caixa, responde 400. Ano de lançamento antes de 1900 ou depois do ano atual também, assim como nota que não seja um número inteiro de 0 a 10. O mesmo artista pode repetir um título em anos diferentes; repetir título e ano, ou ter dois álbuns sem ano com o mesmo título, responde 400. Apagar um artista que tem álbuns responde 409. `/api/albuns/?artista=<id>` lista só os álbuns desse artista; um id inexistente responde 400. `/api/albuns/?sem_nota=true` lista os álbuns sem nota ("quero ouvir") e `?sem_nota=false`, os com nota; outro valor responde 400. `/api/albuns/?genero=rock` lista os álbuns com esse gênero exato, sem diferenciar maiúsculas ("Indie Rock" fica de fora). `/api/albuns/?ordering=-nota` ordena da maior nota para a menor, com os álbuns sem nota no fim; também vale `ano_lancamento` e `titulo`, com ou sem `-`, e outro campo é ignorado. O título é ordenado sem diferenciar maiúsculas, e os empates saem por título.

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
| `biblioteca/tests/` | Testes, um arquivo por assunto (models, login, API, paginação) |
| `docs/REQUIREMENTS.md` | Requisitos funcionais |
| `docs/BACKLOG.md` | Tarefas, decisões e critérios de aceite |
| `docs/decisoes/` | Registros de decisões de arquitetura |
| `CHANGELOG.md` | Mudanças por tarefa |
| `CLAUDE.md` | Instruções para o Claude Code |
| `.claude/skills/` | Skills do Claude Code: `/iniciar-sessao`, `/encerrar-sessao` e `/sincronizar-docs` |
