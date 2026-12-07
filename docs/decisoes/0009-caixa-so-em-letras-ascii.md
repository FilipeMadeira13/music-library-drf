# ADR 0009 – Caixa ignorada só em letras sem acento

- **Status:** Aceito
- **Data:** 2026-12-07
- **Tarefas:** T05, T07, T09, T13, T19 · **Requisitos:** RF02, RF06, RF13

## Contexto

As regras "sem diferenciar maiúsculas" usam `Lower()` (constraints e ordem padrão) e `iexact` (serializers). No SQLite, os dois dependem de `LOWER` e `LIKE`, que só convertem letras ASCII: `LOWER('Á')` continua `Á`, e `'Á' LIKE 'á'` é falso.

Conferido com o `ArtistaSerializer`: com "Água" cadastrado, "ÁGUA" é recusado (só muda a caixa de letras sem acento), mas "água" é aceito como outro artista.

## Decisão

Aceitar o limite: a caixa é ignorada só em letras sem acento. O projeto é pessoal, de um único usuário e de aprendizado, e o custo de tratar o caso não compensa.

## Alternativas consideradas

- **Guardar uma cópia normalizada do texto** (ex.: `nome_normalizado`, com `casefold()`) e usá-la na unicidade, na ordem e no filtro: resolve tudo, mas acrescenta campos e migrações e precisa ser mantida em sincronia.
- **Comparar em Python no serializer**: barra o duplicado na API, mas lê todos os registros a cada validação e deixa a constraint do banco com outra regra.
- **Trocar o SQLite por outro banco**: contraria o RNF02.

## Consequências

- Nomes e títulos que só diferem na caixa de uma letra acentuada podem ser cadastrados duas vezes. Se acontecer, apague ou corrija o repetido.
- `?genero=` (T19) terá o mesmo limite: `?genero=eletrônica` encontra "Eletrônica", mas `?genero=ÉTNICA` não encontra "étnica".
- Na ordem padrão, nomes que começam com letra acentuada vão para o fim ("Zebra" antes de "Água").
- Os testes de caixa usam letras sem acento.
