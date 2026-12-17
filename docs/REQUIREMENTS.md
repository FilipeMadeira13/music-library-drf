# Requisitos: API de biblioteca pessoal de música

## Objetivo
Uma API REST para eu cadastrar os álbuns que ouvi ou quero ouvir, dar notas e organizá-los por artista.
Objetivo de aprendizado: Django REST Framework e, na E8, levar a API até a produção. O projeto também serve de portfólio.

## Usuários
Só eu (usuário único). A versão publicada tem também um usuário de demonstração, que só lê (RF17).

## Requisitos funcionais

### Artistas
- RF01: Cadastrar, listar, ver, editar e apagar artistas.
- RF02: O nome do artista é obrigatório e único.
- RF03: Não é possível apagar um artista que tem álbuns (a API responde com erro).

### Álbuns
- RF04: Cadastrar, listar, ver, editar e apagar álbuns.
- RF05: Campos do álbum:

| Campo | Obrigatório | Regra |
|---|---|---|
| título | sim | texto |
| artista | sim | um artista existente |
| ano de lançamento | não | inteiro entre 1900 e o ano atual |
| gênero | não | texto livre |
| nota | não | ver RF07 |
| avaliado_em | — | preenchido pela API |

- RF06: Não pode haver dois álbuns com o mesmo título e o mesmo ano de lançamento para o mesmo artista. "Sem ano" conta como um valor: só pode haver um álbum sem ano com cada título.

### Avaliação
- RF07: A nota é um número inteiro de 0 a 10 (ex.: 7 é válido, 7.5 não).
- RF08: A nota é opcional. Álbum sem nota significa "quero ouvir".
- RF09: Ao dar ou mudar a nota, a API grava a data em `avaliado_em`. Ao remover a nota, `avaliado_em` volta a ficar vazio.
- RF10: Só a nota atual é guardada (sem histórico).

### Organização e consulta
- RF11: Filtrar álbuns por artista (`?artista=<id>`).
- RF12: Filtrar álbuns sem nota, ou seja, a lista "quero ouvir" (`?sem_nota=true`).
- RF13: Filtrar álbuns por gênero (`?genero=`).
- RF14: Ordenar álbuns por nota, ano ou título (`?ordering=-nota`).
- RF15: Listar os álbuns de um artista (`GET /api/artistas/<id>/albuns/`).
- RF16: Buscar por parte do texto (`?search=`): álbuns por título ou nome do artista, artistas por nome.

### Demonstração
- RF17: Um usuário de demonstração consulta a API publicada, com dados de exemplo, mas não cria, edita nem apaga nada (a API responde 403).

## Requisitos não funcionais
- RNF01: Python + Django + Django REST Framework.
- RNF02: Banco PostgreSQL a partir da T34. Até lá, SQLite.
- RNF03: Roda localmente (`python manage.py runserver`), com Docker Compose (T37) e em uma URL pública com HTTPS (T40).
- RNF04: Todos os endpoints exigem autenticação por token: JWT a partir da T32 (até lá, `TokenAuthentication`). Request sem token, ou com token inválido ou expirado, recebe 401. No navegador, a sessão (login do Django) também autentica.
- RNF05: Erros de validação respondem 400 com uma mensagem clara do campo inválido.
- RNF06: As regras de negócio (nota, unicidade, data de avaliação, proteção do artista) têm testes automatizados (`python manage.py test`).
- RNF07: Segredos (`SECRET_KEY`, senha do banco) lidos de variável de ambiente, nunca no código.
- RNF08: Fuso horário `America/Fortaleza` e idioma `pt-br` (mensagens padrão do Django/DRF em português). O "ano atual" é o ano no fuso local.
- RNF09: Dá para testar a API pelo navegador: admin do Django, API navegável do DRF e Swagger (OpenAPI).
- RNF10: A cobertura dos testes, sem contar migrações e os próprios testes, é de pelo menos 80%.
- RNF11: Todo push e todo pull request rodam os testes, o lint e a cobertura mínima no GitHub Actions.

## Fora do escopo
- Recomendações e integração com APIs externas (Last.fm, Spotify).
- Faixas/músicas individuais e playlists.
- Vários usuários com bibliotecas próprias, rede social (o usuário de demonstração não conta).
- Frontend ou templates HTML (o admin, a API navegável e o Swagger não contam).
- Histórico de notas.

## Como sei que funciona
- Consigo cadastrar um artista e alguns álbuns dele pela API, usando um token.
- Consigo dar nota a um álbum, e notas inválidas (7.5, 11, -1) são recusadas.
- Consigo ver minha lista "quero ouvir" e meus álbuns ordenados pela nota.
- Consigo ver todos os álbuns de um artista.
- `python manage.py test` passa.
- Com o usuário de demonstração, qualquer pessoa consulta a API pela URL pública, sem instalar nada.
