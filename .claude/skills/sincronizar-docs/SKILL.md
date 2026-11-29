---
name: sincronizar-docs
description: Compara o código atual com README.md, CLAUDE.md, docs/BACKLOG.md e docs/decisoes/ desde um commit, tag ou data; lista o que está desatualizado, faltando ou contraditório, propõe diffs nos docs, rascunha ADRs de decisões não registradas e adiciona entradas no CHANGELOG.md. Use quando o usuário pedir para sincronizar, revisar ou atualizar a documentação, ou ao fechar uma tarefa do backlog. Não altera código de produção.
argument-hint: "[commit | tag | data AAAA-MM-DD]  (padrão: merge-base com main)"
---

# Sincronizar a documentação com o código

Referência de comparação: `$ARGUMENTS`

## Regra principal

**Não altere código de produção** (`setup/`, `biblioteca/`, `manage.py`, `requirements.txt`, migrações, testes). Só podem ser escritos: `CHANGELOG.md` e rascunhos de ADR em `docs/decisoes/`. Edições em `README.md`, `CLAUDE.md` e `docs/BACKLOG.md` são **propostas como diff** e só aplicadas se o usuário aprovar.

## 1. Definir o intervalo

- Sem argumento: use `git merge-base HEAD main`.
- Commit ou tag: use como está (confira com `git rev-parse --verify <ref>`).
- Data (`AAAA-MM-DD`): use `git log --since=<data>` e tome como base o pai do commit mais antigo do intervalo.
- Sempre inclua também as mudanças não commitadas (`git status`, `git diff`, `git diff --staged`).

Colete: `git log --oneline <base>..HEAD`, `git diff --stat <base>` e o diff completo dos arquivos relevantes. Diga ao usuário qual base foi usada.

## 2. Ler as fontes

- Código: `setup/settings.py`, `setup/urls.py`, `biblioteca/` (models, serializers, views, filtros, testes), `requirements.txt`, `.env.example`, `.gitignore`.
- Docs: `README.md`, `CLAUDE.md`, `docs/BACKLOG.md` (CA, "Decisões tomadas", "Status"), `docs/REQUIREMENTS.md`, `docs/decisoes/*.md`, `CHANGELOG.md`, `docs/progresso.md`.

Se der, rode `python manage.py test` e `python manage.py check` para confirmar o que os docs afirmam (sem modificar nada).

## 3. Relatório de divergências

Liste em três grupos, cada item com arquivo:linha do doc e a evidência no código/commit:

- **Desatualizado**: o doc descreve algo que mudou (ex.: "Estado atual" do README, status no BACKLOG, CA já cumpridos sem `[x]`, versões de dependências).
- **Faltando**: algo existe no código e não está documentado (endpoint, comando, dependência, convenção, configuração).
- **Contraditório**: dois docs, ou doc e código, dizem coisas diferentes. Lembre que REQUIREMENTS.md e BACKLOG.md são a fonte da verdade; se o código diverge deles, aponte como possível bug e **não** "corrija" o doc para bater com o código sem perguntar.

Também aponte CA marcados `[x]` sem teste ou request que os comprove, e código que adianta tarefas futuras do backlog.

## 4. Propor as edições

Mostre um bloco ` ```diff ` por arquivo. Critérios:

- **CLAUDE.md enxuto**: só comandos, arquitetura, convenções e regras que mudam o comportamento do Claude. Detalhes que já estão no BACKLOG/REQUIREMENTS viram um link, não cópia. Proponha também remoções do que não muda comportamento.
- **README**: instruções para uma pessoa rodar e usar o projeto.
- **BACKLOG**: `[x]` nos CA cumpridos e a tabela "Status" com a data de hoje.
- Português, mensagens com acento, nomes de código sem acento (convenção do projeto).

Pergunte se deve aplicar os diffs. Não aplique sem resposta positiva.

## 5. ADR para decisões não registradas

Uma decisão conta como não registrada quando foi tomada no intervalo (no código, commit ou doc), não é óbvia e não está em nenhuma ADR nem em "Decisões tomadas". Para cada uma, crie `docs/decisoes/NNNN-titulo-curto.md` (próximo número livre) com **Status: Proposto**, seguindo o formato das ADRs existentes:

```markdown
# ADR NNNN – Título

- **Status:** Proposto
- **Data:** AAAA-MM-DD
- **Tarefas:** Txx · **Requisitos:** RFxx/RNFxx

## Contexto
## Decisão
## Alternativas consideradas
## Consequências
```

Se faltar informação sobre o motivo da decisão, escreva a dúvida no Contexto e pergunte ao usuário em vez de inventar. Se não houver decisão nova, diga isso.

## 6. CHANGELOG.md

Adicione as entradas sob `## [Não lançado]` (Keep a Changelog: `Adicionado`, `Alterado`, `Removido`, `Corrigido`), sem duplicar o que já está lá. Uma linha por mudança, citando a tarefa quando houver. Inclua as ADRs criadas e as edições de docs que o usuário aprovou.

## 7. Resumo final

Base usada, contagem de itens por grupo, arquivos escritos (CHANGELOG, ADRs), diffs pendentes de aprovação e dúvidas em aberto. Não faça commit.
