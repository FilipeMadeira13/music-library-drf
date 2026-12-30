---
name: revisar-testes
description: Avalia os testes que escrevi e aponta casos que faltam, sem escrevê-los.
argument-hint: "[tarefa, ex.: T24, ou arquivo de teste]"
disable-model-invocation: true
disallowed-tools: Edit, Write
---

Revise os testes de $ARGUMENTS. Se eu não indicar nada, use os testes do diff atual.
Não escreva nem altere testes.

Leia antes os CA da tarefa no `docs/BACKLOG.md` e as seções "Regras de negócio" e "Testes"
do `CLAUDE.md`.

1. Monte uma tabela: CA ou regra de negócio, teste que o cobre, situação
   (coberto, parcial ou sem teste).
2. Liste no máximo 5 casos que faltam, do mais importante ao menos importante.
   Descreva o cenário em palavras, sem código. Considere limites, entrada inválida,
   permissão e dado inexistente.
3. Aponte testes fracos: os que passariam mesmo com a regra errada, os que dependem
   da ordem de execução e os que testam detalhe interno em vez de comportamento.
4. Faça uma pergunta: "que mudança errada no código nenhum destes testes pegaria?"
   Espere minha resposta e só depois dê a sua.
