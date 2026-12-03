# ADR 0004 – Formatação com Black

- **Status:** Aceito
- **Data:** 2026-12-03
- **Tarefas:** T06 · **Requisitos:** RNF06

## Contexto

Durante a T06, os arquivos de `setup/` e `biblioteca/` foram reformatados ao salvar no VS Code (Ctrl+S): aspas simples viraram duplas, linhas longas foram quebradas com vírgula no fim e todo arquivo passou a terminar com uma quebra de linha. Quem fez isso foi a extensão `ms-python.black-formatter`, com "formatar ao salvar" ligado nas configurações do usuário do editor. O projeto não tem `.vscode/settings.json`, nem `pyproject.toml`, nem o `black` nas dependências.

A dúvida era se o `black` também entraria no `requirements-dev.txt` (para rodar `black --check .` no terminal) ou se bastaria a versão embutida na extensão. Em 2026-12-03 ficou decidido: só a extensão.

## Decisão

- O código Python segue o Black com a configuração padrão (linhas de até 88 caracteres, aspas duplas).
- A formatação é feita pela extensão do VS Code ao salvar, com o Black embutido nela. O `black` não entra no `requirements-dev.txt`, e não há passo de formatação na definição de pronto.

## Alternativas consideradas

- **Sem formatador**: o estilo fica a cargo de cada edição e os diffs misturam mudanças de lógica com mudanças de estilo.
- **Ruff (format + lint)**: mais rápido e também aponta erros, mas é uma ferramenta a mais para aprender, fora do foco em DRF.
- **Black no `requirements-dev.txt` + `black --check` na definição de pronto**: garante o estilo também fora do editor, mas acrescenta um passo a cada tarefa.

## Consequências

- O primeiro salvamento de cada arquivo depois de adotar o Black gerou um diff só de estilo (já feito na T06). Daqui em diante, os diffs mostram só a lógica.
- O código escrito pelo Claude deve seguir o mesmo estilo, para o Ctrl+S não reformatar.
- A configuração vive no editor do usuário, não no repositório: outra máquina pode formatar diferente. Se isso virar problema, esta ADR é revista para fixar o `black` no `requirements-dev.txt` ou versionar um `.vscode/settings.json`.
