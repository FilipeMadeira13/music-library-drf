# ADR 0011 – Validadores de nota e ano no model

- **Status:** Aceito
- **Data:** 2026-12-12
- **Tarefas:** T26 · **Requisitos:** RF05, RF07, RNF05, RNF09

## Contexto

Até a T25, a nota (ADR 0010) e o ano de lançamento (T12) só eram validados no `AlbumSerializer`. Pelo admin, que usa um `ModelForm` e não passa pelo serializer, dava para salvar nota 11 ou ano 1899. A decisão "Regras no admin" do BACKLOG pede que o admin aplique as mesmas regras da API.

## Decisão

- As regras ficam em `biblioteca/validators.py` e são ligadas aos campos do `Album` com `validators=`. O admin e o `full_clean()` passam a usá-las, e o `ModelSerializer` as herda do model.
- **Nota:** `VALIDADORES_NOTA` é uma lista com `MinValueValidator(0)` e `MaxValueValidator(10)`, e não uma função. O `ModelSerializer` reconhece esses dois tipos e os converte em `min_value`/`max_value` do campo, em vez de rodar um validador a mais. Com uma função, a nota `-1` falharia duas vezes: no `min_value=0` que o DRF tira do `PositiveSmallIntegerField` e na função. A resposta teria a mensagem repetida.
- Na conversão, o DRF não aproveita a `message` dos validadores, por isso a mensagem continua em `error_messages`, no `extra_kwargs` do serializer. A constante `ERRO_NOTA` vem de `validators.py`, e as duas mensagens são a mesma string.
- **Ano:** `validar_ano_lancamento` é uma função, porque o limite superior muda a cada ano e é calculado na hora, com `timezone.localdate().year` (ADR 0002). Um `MaxValueValidator` teria um número fixo, gravado na migração. O `validate_ano_lancamento` do serializer foi removido: o DRF copia o validador do model para o campo.
- A migração `0007` só registra os validadores no estado dos campos e não tem SQL. Continua não havendo constraint no banco.

## Alternativas consideradas

- **Validar no `AlbumAdmin` (`clean` de um `ModelForm` próprio)**: corrige só o admin. O `full_clean()` continua aceitando valores inválidos, e as regras ficam escritas em dois lugares.
- **`CheckConstraint` no banco**: protege também o ORM direto, mas não dá para escrever "até o ano atual" numa constraint. Além disso, a mensagem do erro de validação não sairia por campo.
- **Função também para a nota**: deixa os dois validadores com o mesmo formato, mas repete a mensagem da nota `-1`, como explicado acima.

## Consequências

- Mudar a regra da nota ou do ano é feito só em `validators.py`. O serializer não precisa mudar, exceto a mensagem da nota em `error_messages`.
- Um ano negativo agora responde com duas mensagens na chave `ano_lancamento`: a da função e a padrão do DRF ("maior ou igual a 0"). Antes, vinha só a do DRF. Nenhum CA cobre esse caso.
- `Album.objects.create()` e `save()` continuam sem validar: só o `full_clean()`, os formulários e o serializer chamam os validadores.
- A migração `0007` importa `biblioteca.validators.validar_ano_lancamento` pelo caminho. Renomear ou mover a função quebra a migração, a menos que ela também seja ajustada.
- Substitui, na ADR 0010, os trechos "a regra fica em `extra_kwargs`" (agora só a mensagem fica lá) e "o intervalo é validado só na API".
