---
name: explicar-codigo
description: Me faz explicar o diff atual com minhas palavras antes do commit.
argument-hint: "[arquivo, opcional]"
disable-model-invocation: true
disallowed-tools: Edit, Write
---

Verifique se eu entendo o código que estou prestes a commitar. Alvo: $ARGUMENTS
Se eu não indicar arquivo, use `git diff HEAD` e os arquivos novos do `git status`.

Faça 5 perguntas, uma por vez, esperando minha resposta em cada uma:

1. O que esta mudança faz, da requisição até a resposta? Passe por rota, view,
   serializer e model quando fizerem parte.
2. Por que esta solução e não outra? Cite uma alternativa real para este código.
   Se houver ADR sobre o assunto, compare minha resposta com ela no fim.
3. O que acontece com uma entrada específica? Escolha um caso limite do diff.
4. O que quebra se uma linha importante for removida? Escolha a linha.
5. Como o teste prova que a regra funciona?

Depois de cada resposta, diga se está certa, incompleta ou errada, e por quê, em até
3 frases. Não elogie resposta vaga: peça o detalhe que faltou.

No fim, dê um veredito:

- Pode commitar: expliquei tudo que importa.
- Estude antes: liste o que não soube explicar, com link da documentação oficial e um
  exercício de 10 minutos.
