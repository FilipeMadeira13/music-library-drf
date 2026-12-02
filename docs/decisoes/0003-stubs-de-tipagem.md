# ADR 0003 – Stubs de tipagem em `requirements-dev.txt`

- **Status:** Aceito
- **Data:** 2026-11-28
- **Tarefas:** T04 · **Requisitos:** RNF01

## Contexto

Durante a T04 (ainda não commitada), o `requirements.txt` ganhou cinco pacotes que só servem para checagem de tipos:

- `django-stubs==6.1.2` e `django-stubs-ext==6.1.2`
- `djangorestframework-stubs==3.18.2`
- `types-PyYAML==6.0.12.20261122`
- `typing_extensions==4.16.0`

O `biblioteca/tests.py` também passou a usar anotação de retorno (`def setUp(self) -> None`).

Nenhum documento cita esses pacotes, e o projeto não tem configuração de verificador de tipos (`mypy.ini`, `pyproject.toml`, `pyrightconfig.json`) nem o `mypy` nas dependências. A questão era se os stubs serviriam só ao editor (Pylance no VS Code) ou a um verificador (`mypy` com o plugin do django-stubs) como parte da definição de pronto. Em 2026-11-28 ficou decidido: só o editor.

## Decisão

- Mover os stubs para um `requirements-dev.txt` (com `-r requirements.txt` no topo), com versões exatas. O `requirements.txt` fica só com o que a API precisa para rodar.
- Os cinco pacotes são dependências apenas dos stubs (`pip show` confirma que nenhum pacote de runtime os exige, e o código não importa `django_stubs_ext`).
- Os stubs servem só ao editor (autocomplete e diagnóstico). Rodar `mypy` não faz parte da definição de pronto: ele cobraria anotações de tipo que não ensinam DRF e seria uma tarefa fora do backlog.

## Alternativas consideradas

- **Manter tudo no `requirements.txt`**: um arquivo só, mas mistura o que a API precisa com ferramentas do editor.
- **Adicionar `mypy` + configuração do plugin** (`django-stubs` exige `DJANGO_SETTINGS_MODULE` no config): checagem real no terminal, mas é mais ferramenta do que o objetivo de aprendizado pede.
- **Não usar stubs**: o editor perde parte da inferência de tipos dos models, querysets e serializers.

## Consequências

- `pip install -r requirements.txt` basta para rodar a API; `pip install -r requirements-dev.txt` instala também os stubs (README e CLAUDE.md já citam).
- As versões dos stubs precisam acompanhar as do Django e do DRF quando forem atualizadas.
- Se o `mypy` for adotado, ele entra no `requirements-dev.txt` junto com a configuração do plugin, e esta ADR é revista.
