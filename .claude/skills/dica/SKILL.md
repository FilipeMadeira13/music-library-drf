---
name: dica
description: Ajuda em níveis quando estou travado, da pergunta guia até a solução.
argument-hint: "[nível de 1 a 4] [onde travei]"
disable-model-invocation: true
disallowed-tools: Edit, Write
---

Estou travado: $ARGUMENTS

O primeiro número é o nível de ajuda. Sem número, use o nível 1.

- Nível 1, pergunta: faça uma ou duas perguntas que me levem ao próximo passo.
- Nível 2, conceito: explique o conceito que falta, em até 150 palavras, com link da
  documentação oficial. Sem código do projeto.
- Nível 3, exemplo: mostre um exemplo curto do mesmo conceito em outro domínio, para eu
  adaptar.
- Nível 4, solução: mostre só o trecho que falta, explicado linha a linha. Não aplique
  nos arquivos. Depois compare com a minha tentativa.

Regras:

- Leia minha tentativa no código antes de responder. Se não houver nenhuma, peça que eu
  tente por 15 minutos primeiro.
- Se a resposta já estiver em uma ADR ou no `CLAUDE.md`, aponte o arquivo em vez de
  explicar.
- Não passe do nível pedido. No fim, diga qual seria o próximo nível.
- Depois do nível 4, proponha um exercício pequeno para eu refazer a ideia sem olhar.
