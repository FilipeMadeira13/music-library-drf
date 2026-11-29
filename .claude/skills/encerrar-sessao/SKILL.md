---
name: encerrar-sessao
description: Encerra a sessão de trabalho atualizando docs/progresso.md (feito com hashes, onde paramos, próximos passos, dúvidas), o status no docs/BACKLOG.md, o CLAUDE.md (só convenções e comandos novos essenciais) e criando ADRs para decisões não óbvias da sessão; no fim mostra o diff para revisão, sem commitar. Use quando o usuário disser que vai encerrar, fechar ou terminar a sessão, ou pedir para registrar onde paramos.
argument-hint: "[observações da sessão, opcional]"
---

# Encerrar a sessão

Observações do usuário: `$ARGUMENTS`

## Regras

- Só escreva em: `docs/progresso.md`, `docs/BACKLOG.md`, `CLAUDE.md`, `docs/decisoes/` e, se uma tarefa foi fechada hoje, `CHANGELOG.md` (regra do CLAUDE.md). **Não toque em código, testes, migrações nem `requirements*.txt`.**
- **Não faça commit, push nem `git add`.** O usuário revisa o diff antes.
- Nada de inventar: todo hash vem do `git log`, todo "teste passa" vem de uma execução real nesta sessão. Se não der para confirmar, escreva isso.
- Português; mensagens com acento, nomes de código sem acento.

## 1. Levantar o que aconteceu

Rode e leia (em paralelo quando possível):

- `git status`, `git branch -vv`, `git log --oneline --decorate -20`
- `git log --since=<data da última entrada do progresso.md> --format='%h %ad %s' --date=short --all`
- `git diff` e `git diff --staged` (trabalho ainda não commitado)
- `gh pr list --state all --limit 5` (se o `gh` estiver disponível) para ligar commits a PRs e merges
- `python manage.py test` com o virtualenv ativo, para registrar o estado real dos testes

Releia `docs/progresso.md`, a seção "Status" e os CA da tarefa atual no `docs/BACKLOG.md`, o `CLAUDE.md` e os títulos das ADRs em `docs/decisoes/`.

Junte isso com o que foi conversado na sessão: decisões tomadas, convenções combinadas, dúvidas levantadas ou respondidas.

## 2. `docs/progresso.md`

A entrada mais recente fica no topo, com a data de hoje (`## AAAA-MM-DD`). Se já existe uma entrada de hoje, atualize-a em vez de criar outra. Mantenha as seções:

- **Feito**: por tarefa, com o hash curto de cada commit e o PR/merge quando houver (ex.: `829b7c4 T04: adiciona o endpoint do token`; PR #4, merge `9af4ca8`). Inclua ADRs e mudanças de docs. Trabalho não commitado aparece como "sem commit".
- **Anteriores**: resumo de uma linha por dia das entradas antigas; não apague histórico.
- **Onde paramos**: estado real agora (branch atual, o que está commitado ou não, testes passando ou não). Corrija o que a entrada anterior dizia e deixou de ser verdade.
- **Próximos passos**: lista numerada, começando pela próxima tarefa do backlog na ordem sugerida, com a branch prevista e os CA principais.
- **Dúvidas em aberto**: mantenha as que continuam sem resposta, retire as resolvidas (e diga onde foram resolvidas: ADR, CLAUDE.md, conversa) e acrescente as novas. Se não souber se uma foi resolvida, mantenha e pergunte.

## 3. `docs/BACKLOG.md`

- Tabela "Status": data de hoje em "Atualizado em", cada tarefa com o estado real (Concluída com o PR, Em andamento com a branch, **Próxima**, A fazer).
- Marque com `[x]` só os CA cobertos por teste ou conferidos por request nesta ou em sessão anterior. CA sem comprovação ficam `[ ]` e viram uma dúvida.
- Se uma decisão de hoje muda "Decisões tomadas", acrescente a linha lá.
- Não altere o texto dos CA sem perguntar: o BACKLOG é fonte da verdade.

## 4. `CLAUDE.md`

Só o essencial: comandos novos, convenções combinadas hoje e regras que mudam como o Claude trabalha. Detalhes que já estão no BACKLOG, REQUIREMENTS ou numa ADR viram link, não cópia. Se nada mudou, não edite e diga isso.

## 5. ADRs em `docs/decisoes/`

Uma ADR por decisão não óbvia tomada hoje que ainda não está registrada (em ADR ou em "Decisões tomadas"). Use o próximo número livre e o formato das existentes:

```markdown
# ADR NNNN – Título

- **Status:** Aceito        (decidido com o usuário) | Proposto (inferido, falta confirmar)
- **Data:** AAAA-MM-DD
- **Tarefas:** Txx · **Requisitos:** RFxx/RNFxx

## Contexto
## Decisão
## Alternativas consideradas
## Consequências
```

Se faltar o motivo de uma decisão, escreva a lacuna no Contexto e pergunte em vez de inventar. Se não houve decisão nova, diga isso.

## 6. `CHANGELOG.md` (só se uma tarefa foi fechada hoje)

Se a tarefa fechada ainda não está em `## [Não lançado]`, acrescente a entrada (Keep a Changelog). Não duplique.

## 7. Mostrar o diff

- `git diff -- docs/progresso.md docs/BACKLOG.md CLAUDE.md CHANGELOG.md docs/decisoes/`
- Para arquivos novos (ADRs), que não aparecem no `git diff`: `git diff --no-index /dev/null <arquivo>`.

Mostre o diff ao usuário num bloco ` ```diff `, seguido de um resumo curto: o que mudou em cada arquivo, ADRs criadas, dúvidas que precisam de resposta e a mensagem de commit sugerida (ex.: `T05: atualiza progresso, status e ADR 0004`). Pare aqui e espere a revisão.
