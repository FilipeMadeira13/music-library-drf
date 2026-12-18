# ADR 0013 – `drf-spectacular` no Django 6.1

- **Status:** Aceito
- **Data:** 2026-12-17
- **Tarefas:** T29 · **Requisitos:** RNF09

## Contexto

O BACKLOG escolheu o `drf-spectacular` para gerar o schema OpenAPI. A versão 0.30.0, a mais recente, declara suporte até o Django 6.0, e o projeto usa o 6.1. No mesmo dia, a T32 (JWT) ficou em espera porque o `simplejwt` também não declara suporte ao 6.1 (ADR 0012). É preciso explicar por que os dois casos tiveram respostas diferentes.

## Decisão

- Usar o `drf-spectacular` 0.30.0 no Django 6.1:
  - ele só gera documentação. Uma falha afeta o schema, não o acesso à API nem os dados. O `simplejwt` cuidaria da autenticação;
  - a configuração de testes dele inclui a branch principal do Django. A do `simplejwt` para no 6.0;
  - para o `simplejwt`, o BACKLOG já mandava esperar. Para o `drf-spectacular`, não há essa regra.
- Os testes conferem o **conteúdo** do schema, e não só a validação. Sem ajustes, `/api/artistas/{id}/albuns/` saía como um artista e `sem_nota` como inteiro, sem nenhum erro ou aviso.
- As correções ficam em `extend_schema`, nas views, e só mudam a documentação.

## Alternativas consideradas

- **Esperar o suporte oficial**: pararia a T29 e a T30, e a T24 depende delas.
- **Gerador de schema do próprio DRF**: não traz dependência tão grande, mas está obsoleto, e a documentação do DRF recomenda o `drf-spectacular`.

## Consequências

- Ao atualizar o Django, o DRF ou o `drf-spectacular`, os testes de `test_schema.py` mostram se o schema mudou.
- Um endpoint novo cuja resposta não seja a do `serializer_class` da view precisa de `extend_schema` e de um teste do conteúdo.
- O limite de 1900 ao ano atual não aparece no schema, porque `validar_ano_lancamento` é uma função (ADR 0011). A API continua validando.
