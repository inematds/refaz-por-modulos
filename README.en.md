# Rebuild by Module

[![Rebuild by Module](guia/assets/banner-en.jpg)](https://inematds.github.io/refaz-por-modulos/guia/en/)

[User guide](https://inematds.github.io/refaz-por-modulos/guia/en/) · [Português](README.md) · [English](README.en.md) · [Español](README.es.md)

**Three views are available.** The guide lays out the learning path, [PLAYBOOK.en.md](PLAYBOOK.en.md) provides the manual, and this repository contains the runnable kit.

🎬 Videos are in production.

[Build from scratch (playbook)](PLAYBOOK.en.md) · [MIT License](LICENSE) · v1.0.0

You can take a behavior you saw in a public demo and build it into your own app with interchangeable components. The kit compares local Git repositories by module and helps you organize the rehearsal before recording. In the worked example, the same task file feeds two report formats.

```sh
./relatorio exemplos/tarefas.txt
./relatorio --formato quadro exemplos/tarefas.txt
```

```text
Total: 4 | Concluídas: 2 | Pendentes: 2
Em aberto (2 de 4)
- Reservar a sala
- Enviar os convites
```

This is the public reference demo for the exercise. The output above shows two runs. You can also use standard input. Each UTF-8 line starts with `[ ]`, `[x]`, or `[X]`, followed by a space and a description. The report skips blank lines. An invalid task stops the report and identifies the line.

## The process from start to finish

Use Linux with Python 3.10+, Git 2.39+, and PyYAML 6 already installed. Run the commands from the repository root. The kit runs locally without services or credentials.

1. Prepare two alternatives for the exercise. Run `D=$(mktemp -d)` and `./materializar "$D"`. The script creates a Git revision in each temporary copy. Repeat the procedure to verify that the revision IDs match.
2. Have two observers review the demo above independently. Use `./ensaio-demo exemplos/demo.yaml` to compare their notes against the three criteria.
3. Define your own plan. Use `cat exemplos/tarefas.txt` to check which lines should count and which task names should appear.
4. Generate the matrix with `./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro"`. Run `cat "$D/linha/LICENSE" "$D/quadro/LICENSE"` and review the notices before making your selection.
5. Use evidence to prioritize public requests. In this exercise, compare the simulated request to see task names with the output of `./relatorio exemplos/tarefas.txt`.
6. Switch modules with `./relatorio --formato quadro exemplos/tarefas.txt`. Have the agent or human observer review the output. Read the previous record with `./ensaio-demo exemplos/demo.yaml --registro exemplos/registro.yaml`. Run `python3 -m unittest -v` to test the kit and `python3 -m unittest discover -v -s amostras/quadro` to run the sample test.

## How to read the matrix

Pass the YAML file and one or more local Git roots containing `.git`. The columns R1, R2, and so on follow the argument order. The map contains a single key, `modulos`. Each name maps to a list of path patterns called globs. A match against any pattern in the list is enough. See [the map](exemplos/mapa.yaml).

- Use paths relative to the repository root and `/` as the separator. Patterns are case-sensitive. `*` matches part of a name, `?` matches one character, and `**` occupies an entire path segment and matches zero or more directories. Quote the patterns. Bracket expressions and paths containing `..` are invalid.
- The script resolves `HEAD`, the current revision, and passes its ID to `git ls-tree -r -l -z`. It adds up the byte sizes of tracked files in that revision. It counts symbolic links by the size of their target text and skips submodules, local changes, and files outside the revision.
- A dash indicates that no path matched. The names show where to look. Assess quality and verify functionality by inspecting the matched files.
- The search for names such as `LICENSE`, `COPYING`, and `NOTICE`, and directories named `licenses`, identifies documents for human review. The test inventory looks for names such as `test_*.py`, `*.spec.js`, and directories named `tests`. Both searches can miss files or include irrelevant candidates.
- The comparison reads metadata only. It leaves repository modules unimported, tests unrun, and missing objects unfetched. The app uses its own source files from `amostras/`. The temporary copies are for inspection.

## How to record what you observed

Use [the script](exemplos/demo.yaml) and create a new file based on [the sample record](exemplos/registro.yaml). Each step has an `id`, `acao`, and `esperado`. Each observation has the same `id`, an `autor` (`humano` or `agente`), a `status` (`ok` or `falha`), and visible `evidencia`. Record the actual output. Omit steps you have yet to observe. If there are no observations, generate only the checklist.

IDs must be 1 to 64 characters long. They start with an ASCII letter or digit and can also contain hyphens and underscores after the first character. Use single-line text values. Quote numbers and booleans. The reader uses PyYAML `safe_load` and rejects duplicate keys, extra fields, aliases, and empty lists. Treat commands in YAML as text. The rehearsal displays that text and summarizes reported results. Evidence verification requires a separate review.

| Code | Meaning |
|---|---|
| 0 | Command completed. For the rehearsal, it generated the checklist or the record marks all steps as `ok`. |
| 1 | At least one reported failure, even if some steps are still pending. |
| 2 | Invalid input, a file issue, or a Git error. |
| 3 | Partial record with no reported failures. |

To reproduce the intentional failure, ask for task names and use `--formato linha`. Run `./ensaio-demo exemplos/demo.yaml --registro exemplos/falha.yaml`. The output shows one failure and two pending steps.

For a rehearsal with voice interaction, see [teste-voz-sozinho](https://inematds.github.io/teste-voz-sozinho/guia/).

Format documentation is available for [Git ls-tree](https://git-scm.com/docs/git-ls-tree), [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation), and the [MIT License](https://opensource.org/license/mit).