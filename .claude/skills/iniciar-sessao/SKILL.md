---
name: iniciar-sessao
description: Abre a sessão de trabalho lendo CLAUDE.md, docs/BACKLOG.md, docs/progresso.md e os ADRs em docs/decisoes/, e responde em até 8 linhas onde o projeto está, qual a próxima tarefa, as pendências da sessão anterior e as inconsistências entre os docs e o código. Só lê, não edita nada. Use quando o usuário disser que vai começar, abrir ou retomar a sessão, ou perguntar onde paramos.
argument-hint: "[foco da sessão, opcional]"
---

# Iniciar a sessão

Foco informado pelo usuário: `$ARGUMENTS`

## Regras

- **Somente leitura.** Não edite, crie nem apague arquivos; não rode `makemigrations`, `migrate`, `git checkout`, `git add` nem nada que altere o estado. Edições ficam para depois de o usuário responder.
- Nada de inventar: cada afirmação sai dos arquivos lidos, do `git` ou de um comando rodado agora. Se não der para confirmar, diga.
- Português; nomes de código sem acento.

## 1. Ler os documentos

Leia por inteiro (em paralelo):

- `CLAUDE.md`
- `docs/BACKLOG.md` (seção "Status", "Decisões tomadas" e os CA da próxima tarefa)
- `docs/progresso.md` (a entrada mais recente: "Onde paramos", "Próximos passos", "Dúvidas em aberto")
- Todos os arquivos de `docs/decisoes/`

## 2. Conferir com o código

Rode e leia (em paralelo):

- `git status` e `git branch --show-current`
- `git log --oneline -10`
- `ls biblioteca/` e o conteúdo de `biblioteca/models.py`, `biblioteca/tests.py` (ou `biblioteca/tests/`), `setup/urls.py`, `setup/settings.py` e `requirements*.txt`
- `ls biblioteca/migrations/`
- `python manage.py test` (só leitura do resultado; se o virtualenv não estiver ativo, use `.venv/bin/python`)

Procure inconsistências como:

- Status no BACKLOG ou "Onde paramos" divergindo do `git log`, da branch atual ou do que existe no código (ex.: tarefa marcada como próxima já implementada, CA marcado `[x]` sem código/teste).
- Número de testes ou resultado de `manage.py test` diferente do registrado em `progresso.md`.
- CLAUDE.md citando arquivo, pasta, comando ou configuração que não existe (ou o contrário).
- ADR referenciado e ausente, ou numeração com lacuna.
- Algo no código que antecipa tarefa futura (regra "não adiante tarefas futuras").

## 3. Responder

**No máximo 8 linhas**, em três blocos:

- **Ponto atual e próxima tarefa:** épico/tarefas concluídas, branch atual, e a próxima tarefa do plano com uma frase dos CA.
- **Pendências da sessão anterior:** as dúvidas em aberto não resolvidas e o que ficou sem commit.
- **Inconsistências:** cada uma em uma linha curta, com o arquivo; se não houver, diga "nenhuma encontrada".

Se `$ARGUMENTS` indicar um foco diferente da próxima tarefa do plano, aponte isso na resposta. Termine sem editar nada e aguarde o usuário.
