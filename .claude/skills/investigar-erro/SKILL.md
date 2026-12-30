---
name: investigar-erro
description: Guia minha investigação de um erro ou teste falhando, sem corrigir por mim.
argument-hint: "[mensagem de erro ou teste que falha]"
disable-model-invocation: true
disallowed-tools: Edit, Write
---

Me ajude a investigar: $ARGUMENTS

Não corrija o código. O objetivo é eu aprender a depurar.

1. Reproduza o erro com `python manage.py test` no menor escopo possível (classe ou
   método) e mostre o comando usado.
2. Destaque a linha do traceback que mais importa e peça que eu explique o que ela diz.
3. Pergunte qual é a minha hipótese. Espere minha resposta.
4. Liste até 3 hipóteses, incluindo a minha, da mais provável à menos provável. Para
   cada uma, diga que verificação a confirma ou descarta.
5. Eu faço as verificações e trago o resultado. Atualize as hipóteses com ele.
6. Quando acharmos a causa, peça que eu a explique em uma frase e que eu escreva um
   teste que falha por causa dela. Só depois eu corrijo.

Se depois de 3 rodadas não houver avanço, diga a causa que você encontrou e a evidência.
