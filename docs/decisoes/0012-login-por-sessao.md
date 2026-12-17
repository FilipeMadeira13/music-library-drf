# ADR 0012 – Login por sessão na API navegável

- **Status:** Aceito
- **Data:** 2026-12-17
- **Tarefas:** T28 · **Requisitos:** RNF04, RNF09

## Contexto

A API navegável do DRF permite testar os endpoints pelo navegador, mas o navegador não envia o header `Authorization` sozinho. Só com a `TokenAuthentication`, toda página responde 401.

A T28 viria depois da T32 (JWT). Em 2026-12-17, a última versão do `djangorestframework-simplejwt` (5.5.1) declara suporte até o Django 5.2, e os testes da branch principal vão até o 6.0. O projeto usa o 6.1. Como o BACKLOG prevê para esse caso, a T32 fica em espera e a T28 segue com a `TokenAuthentication`.

## Decisão

- `SessionAuthentication` entra em `DEFAULT_AUTHENTICATION_CLASSES` como **segunda** classe, depois da `TokenAuthentication`.
- O login e o logout ficam em `/api-auth/`, com as views prontas do DRF (`rest_framework.urls`).
- A ordem importa: o DRF monta o `WWW-Authenticate` a partir da primeira classe. A `SessionAuthentication` não tem esse header; se viesse primeiro, uma requisição sem credencial receberia 403 em vez de 401.

## Alternativas consideradas

- **Só token, com uma extensão do navegador que envie o header**: não muda a API, mas exige configurar cada navegador.
- **`BasicAuthentication`**: o navegador pede usuário e senha, mas os reenvia em toda requisição e não tem logout.
- **Ligar a sessão só em algumas views**: repete configuração, e toda a API deve abrir no navegador.

## Consequências

- O navegador envia o cookie de sessão sozinho, então a escrita por sessão exige o token de CSRF (sem ele, 403). A API navegável já o envia. Por token, o CSRF não é exigido.
- Quem entra no admin também fica logado na API navegável, e vice-versa: a sessão é a mesma.
- `POST /api/token/` usa as classes globais: feito com um cookie de sessão e sem CSRF, responde 403. Com `curl`, sem cookies, nada muda.
- Quando a T32 for feita, a `JWTAuthentication` ocupa o lugar da `TokenAuthentication` e continua em primeiro.
