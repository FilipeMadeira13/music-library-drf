---
name: planejar-tarefa
description: Planeja uma tarefa do docs/BACKLOG.md em passos pequenos, sem escrever código.
argument-hint: "[tarefa, ex.: T34]"
disable-model-invocation: true
disallowed-tools: Edit, Write
---

Planeje comigo a tarefa $ARGUMENTS do `docs/BACKLOG.md`. Não escreva nem altere código.

1. Leia no `docs/BACKLOG.md` a tarefa, os critérios de aceite (CA) e as "Decisões
   tomadas". Leia também os requisitos citados em `docs/REQUIREMENTS.md`, as ADRs ligadas
   ao assunto em `docs/decisoes/` e o código relacionado. Se uma dependência da tarefa
   não estiver concluída, avise e pare.
2. Antes de propor qualquer coisa, pergunte como eu faria. Espere minha resposta.
3. Compare minha ideia com o que você encontrou no código. Diga o que está bom,
   o que falta e o que eu entendi errado.
4. Monte o plano final com:
   - no máximo 6 passos, cada um com o arquivo envolvido;
   - os testes, um por CA, descritos em uma frase;
   - os conceitos que preciso dominar, com link da documentação oficial;
   - o maior risco e como perceber cedo que deu errado.
5. Se a tarefa não couber em uma sessão de 60 a 90 minutos, proponha como dividir em
   sessões, cada uma terminando com os testes passando.

Termine perguntando se aprovo o plano. Não comece a implementação.
