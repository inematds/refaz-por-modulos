# Rebuild in Modules

[![Rebuild in Modules](guia/assets/banner-en.jpg)](https://inematds.github.io/refaz-por-modulos/guia/en/)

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

## How much it costs

The guide and the kit are free and open. The programs run on your computer, with no usage fees. AI is optional: to use the ready-made prompts, you need a Claude Code or Codex subscription. Check the price on the official website.

- **🧠 AI:** If you want, it reads the demo, writes the plan, suggests modules, ranks what users ask for, and helps with the trial run. This uses up your plan's limit.
- **⚙️ Software, no AI:** Compares the local copies of the projects, generates the reports, builds the trial run checklist, and runs the tests. Uses no AI.

## What’s in the kit

This kit helps you compare open-source projects, change one part of your app without rebuilding the rest, and check the demo before you record it. Here’s what you get:

**The main pieces**

- **[Project comparer](comparar-repos)**: shows in a table which files in each project match the pieces you're looking for and points to licenses and tests to check.
- **[Piece map](exemplos/mapa.yaml)**: tells the comparer which file names to look for with each piece; you replace the names with the ones from your own case.
- **[Rehearsal checklist](ensaio-demo)**: turns your script into a list of steps and adds up the passes, failures, and open items you wrote down.
- **[Sample app with a swappable component](relatorio)**: reads a task list and shows the totals or the names of the open tasks, depending on the format you choose.
- **[Two output components](amostras)**: receive the same data and build different text: a single line of totals or a board of task names.

**What comes with it**

- **[Playbook with prompts for the AI](PLAYBOOK.en.md)**: teaches you to build the kit starting from an empty folder and includes seven ready-to-use prompts to guide the AI at each step.
- **[Rehearsal script and logs](exemplos)**: show how to write each step and note what you saw, with one run that passes and another with a failure added on purpose.
- **[Made-up task list](exemplos/tarefas.txt)**: includes four fictional tasks so you can test the app without using personal data.
- **[Practice project creator](materializar)**: creates two small projects with Git history, ready for you to practice the comparison.
- **[Kit tests](test_kit.py)**: check the kit's programs with passing and failing cases, such as an invalid list and an incomplete log.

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
- A dash indicates that no path matched. The names show where to look. The matrix neither assesses quality nor proves functionality.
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