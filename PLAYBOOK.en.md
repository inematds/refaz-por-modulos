# How to rebuild a function and replace one component at a time

You’ll turn a list into two terminal reports. Switching formats preserves how the list is read and counted. The README demo and the two MIT-licensed samples are original teaching materials.

```text
public demo + public requests → observed behavior → your own requirements
local open-source code → file path matrix → human review → selection
text → ler_tarefas → contar → formatar (linha or quadro) → terminal
script → deliberate observation → record by ID → rehearsal summary
```

Work only with public demos and documentation, your own requirements, and open-source code whose license you’ve verified. Create your own presentation. Exclude binaries, exploitation, attempts to bypass restrictions, copied screens, and private materials.

## Before you start

Kit v1.0.0. Tested on Linux with Python 3.12.3, Git 2.43.0, and PyYAML 6.0.1. On December 20, 2026, the local run incurred R$ 0 in service charges. It made no network, API, or model calls. Human time, equipment, energy, and subscriptions were outside the measurement.

Start at the root of your local copy of the kit. Use the same Bash session throughout. The command creates an empty directory and copies only the required files. The prompts are optional and intended for subscription access to Claude Code or Codex. You can complete the local walkthrough on your own. Keep private data out of the prompts.

From an empty workspace, clone the kit and enter it:

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

```bash
origem=$PWD
oficina=$(mktemp -d)
cd "$oficina"
cp -R "$origem"/{README.md,PLAYBOOK.md,LICENSE,.gitignore,requirements.txt,kit.py,relatorio,materializar,comparar-repos,ensaio-demo,test_kit.py,amostras,exemplos} .
python3 -V
git --version
python3 -c 'import yaml; print(yaml.__version__)'
D=$(mktemp -d)
echo "$oficina" "$D"
```

Check the versions before continuing. The first directory contains the kit. The second holds the repositories and work records.

```text
.
├── README.md                  learning path and demo
├── PLAYBOOK.md                build instructions
├── LICENSE                    kit MIT notice
├── .gitignore                 caches, virtual environment, and logs
├── requirements.txt           supported PyYAML version range
├── kit.py                     safe reading, validation, and local Git
├── materializar               sets up the two sample repositories
├── comparar-repos             matches file paths against the map
├── ensaio-demo                lists steps and summarizes observations
├── relatorio                  reader, counter, and format selection
├── test_kit.py                local unittest suite
├── amostras/
│   ├── linha/
│   │   ├── LICENSE            MIT notice for the first sample
│   │   └── resumo.py          totals on one line
│   └── quadro/
│       ├── LICENSE            MIT notice for the second sample
│       ├── listagem.py        names of open tasks
│       └── test_listagem.py   sample test for the inventory
└── exemplos/
    ├── tarefas.txt            four-task input
    ├── mapa.yaml              patterns by module
    ├── demo.yaml              observation criteria
    ├── registro.yaml          evidence from the successful run
    └── falha.yaml             run with a deliberately swapped format
```


### Files for the first working version

In an empty folder, create the directory tree above and write the complete files below. For longer files, follow the excerpts and consult the linked implementation. Keep the MIT notices next to the samples.

#### `relatorio`

```python
#!/usr/bin/env python3
"""Leia tarefas de um arquivo UTF-8 ou da entrada padrão."""
import argparse
import re
import sys
from pathlib import Path

from amostras.linha import resumo
from amostras.quadro import listagem

FORMATOS = {"linha": resumo.formatar, "quadro": listagem.formatar}


def ler_tarefas(linhas):
    for numero, linha in enumerate(linhas, 1):
        if not linha.strip():
            continue
        resultado = re.fullmatch(r"\[([ xX])\]\s+(.+)", linha.strip())
        if not resultado or not resultado[2].isprintable():
            raise ValueError(f"linha {numero} inválida. Use [ ] tarefa ou [x] tarefa")
        yield resultado[1] != " ", resultado[2]


def contar(tarefas):
    total = 0
    pendentes = []
    for feita, nome in tarefas:
        total += 1
        if not feita:
            pendentes.append(nome)
    return total, pendentes


def gerar(linhas, formatar, leitor=ler_tarefas, agregador=contar):
    return formatar(*agregador(leitor(linhas)))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("arquivo", nargs="?", type=Path)
    cli.add_argument("--formato", choices=FORMATOS, default="linha")
    args = cli.parse_args()
    try:
        if args.arquivo:
            with args.arquivo.open(encoding="utf-8") as linhas:
                print(gerar(linhas, FORMATOS[args.formato]))
        else:
            print(gerar(sys.stdin, FORMATOS[args.formato]))
    except (OSError, ValueError) as erro:
        cli.error(str(erro))


if __name__ == "__main__":
    main()
```

#### `amostras/linha/resumo.py`

```python
def formatar(total, pendentes):
    return f"Total: {total} | Concluídas: {total - len(pendentes)} | Pendentes: {len(pendentes)}"
```

#### `amostras/quadro/listagem.py`

```python
def formatar(total, pendentes):
    linhas = [f"Em aberto ({len(pendentes)} de {total})"]
    return "\n".join(linhas + [f"- {nome}" for nome in pendentes])
```

#### `amostras/quadro/test_listagem.py`

```python
import unittest
from listagem import formatar


class TestQuadro(unittest.TestCase):
    def test_vazio(self):
        self.assertEqual(formatar(0, []), "Em aberto (0 de 0)")
```

#### `materializar`

```python
#!/usr/bin/env python3
"""Crie as duas amostras didáticas em um diretório temporário indicado."""
import argparse
from pathlib import Path
import shutil
import tempfile

from kit import executar, exigir, git


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("destino", type=Path)
    destino = cli.parse_args().destino.resolve()
    destino.mkdir(parents=True, exist_ok=True)
    raiz = Path(__file__).resolve().parent / "amostras"
    for nome, fontes in [("linha", ["resumo.py"]), ("quadro", ["listagem.py", "test_listagem.py"])]:
        alvo = destino / nome
        with tempfile.TemporaryDirectory(dir=destino) as temporario:
            repo = Path(temporario) / nome
            repo.mkdir()
            for arquivo in ["LICENSE", *fontes]:
                shutil.copyfile(raiz / nome / arquivo, repo / arquivo)
            git(repo, "init", "--template=", "-b", "main")
            git(repo, "add", "--", "LICENSE", *fontes)
            git(repo, "commit", "-m", f"Amostra didática MIT: {nome}")
            commit = git(repo, "rev-parse", "HEAD")
            exigir(not alvo.is_symlink(), f"destino inválido: {alvo}")
            if alvo.exists():
                exigir((alvo / ".git").is_dir() and git(alvo, "rev-parse", "HEAD") == commit,
                       f"destino já ocupado: {alvo}")
            else:
                repo.rename(alvo)
            print(nome, commit.decode().strip())


if __name__ == "__main__":
    executar(main)
```

#### `ensaio-demo`

```python
#!/usr/bin/env python3
"""Liste ações para observação manual ou confira um registro de ensaio."""
import argparse
from kit import campos, executar, exigir, identificador, ler, lista, texto


def indexar(arquivo, raiz, esquema):
    itens = {}
    for item in lista(ler(arquivo, raiz), raiz):
        campos(item, esquema)
        chave = identificador(item["id"])
        exigir(chave not in itens, f"ID duplicado: {chave}")
        for campo, valor in item.items():
            texto(valor, campo)
        itens[chave] = item
    return itens


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("roteiro")
    cli.add_argument("--registro")
    args = cli.parse_args()
    passos = indexar(args.roteiro, "passos", "id acao esperado")
    registros = {}
    if args.registro is not None:
        registros = indexar(args.registro, "registros", "id status autor evidencia")
        for chave, r in registros.items():
            exigir(chave in passos, f"ID desconhecido: {chave}")
            exigir(r["status"] in ("ok", "falha"), "status exige ok ou falha")
            exigir(r["autor"] in ("humano", "agente"), "autor exige humano ou agente")
    falhas = pendentes = 0
    print("Checklist manual. Apenas declarações do observador.")
    for chave, passo in passos.items():
        r = registros.get(chave)
        estado = r["status"] if r else "pendente"
        print(f"[{estado}] {chave} | {passo['acao']} | Esperado: {passo['esperado']}")
        if r:
            print(f"  {r['autor']}: {r['evidencia']}")
            falhas += estado == "falha"
        else:
            pendentes += 1
    print(f"OK declarados: {len(registros)-falhas} | Pendentes: {pendentes} | Falhas: {falhas}")
    if args.registro is not None:
        return 1 if falhas else 3 if pendentes else 0


if __name__ == "__main__":
    executar(main)
```

#### `requirements.txt`

```text
PyYAML>=6.0,<7
```

#### [`kit.py`](kit.py)

```python
def git(pasta, *args):
    ambiente = dict(PATH=os.defpath, GIT_CONFIG_NOSYSTEM="1",
                    GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="",
                    GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1",
                    GIT_TERMINAL_PROMPT="0", LC_ALL="C",
                    GIT_AUTHOR_DATE="2026-12-20T00:00:00Z",
                    GIT_COMMITTER_DATE="2026-12-20T00:00:00Z")
    try:
        return subprocess.run(
            ["git", "--no-pager", "-c", "core.hooksPath=/dev/null",
             "-c", "core.fsmonitor=false", "-c", "user.name=inematds",
             "-c", "user.email=inematds@gmail.com", *args],
            cwd=pasta, env=ambiente, stdin=subprocess.DEVNULL,
            capture_output=True, check=True, timeout=30).stdout
    except (subprocess.SubprocessError, OSError) as erro:
        raise ValueError(f"Git falhou em {pasta!s} ({args[0]}). Confira a raiz, HEAD e objetos locais.") from erro
```

#### [`comparar-repos`](comparar-repos)

```python
def snapshot(pasta):
    exigir((pasta / ".git").exists(), f"fora da raiz Git: {pasta}")
    commit = git(pasta, "rev-parse", "--verify", "HEAD^{commit}").strip()
    exigir(re.fullmatch(rb"[a-f0-9]{40}(?:[a-f0-9]{24})?", commit), "HEAD inválido")
    dados = git(pasta, "ls-tree", "-r", "-l", "-z", commit.decode())
    arquivos = {}
    for item in dados.split(b"\0"):
        if not item:
            continue
        meta, nome = item.split(b"\t", 1)
        modo, tipo, _, tamanho = meta.split()
        if tipo == b"commit":
            continue
        exigir(tipo == b"blob" and tamanho.isdigit(), "arquivo Git sem tamanho")
        arquivos[nome.decode("utf-8", "surrogateescape")] = int(tamanho)
    return commit.decode(), arquivos
```

```bash
chmod +x relatorio materializar comparar-repos ensaio-demo
python3 -m unittest -v
```

## 1. Track open-source alternatives

Select local source files with known origins. The script creates the `linha` and `quadro` repositories with their respective MIT notices. Read [materializar](materializar) for the exact list of source files. Each copy gets an initial revision with a fixed date. A different repository at the same destination causes an error and remains intact.

```bash
./materializar "$D" > "$D/inicial.log"
./materializar "$D" > "$D/atual.log"
diff -u "$D/inicial.log" "$D/atual.log"
cat "$D/atual.log"
```

Check for two lines containing the names and revision IDs. The comparison should produce no output. To track real alternatives, save a dated copy of the matrix. Compare revision IDs when you receive another local copy. Review the changes before reusing a component.

> Claude Code or Codex via subscription — Read both local inventories. List the alternatives, their revisions, and what changed since the last review. Use only the supplied documents. Avoid running code from the alternatives. Flag each license for verification.

## 2. Identify behaviors with independent agents

Provide only the public demo. Have each agent record inputs, actions, outputs, and questions in a separate session. Keep the records separate until you compare them. To practice without a model, review the demo yourself and record that a second assessment is missing.

```bash
sed -n '1,/^## O processo/p' README.md > "$D/demo.log"
cat "$D/demo.log"
cat exemplos/demo.yaml
./ensaio-demo exemplos/demo.yaml > "$D/checklist.log"
cat "$D/checklist.log"
```

> Claude Code via subscription, observer A — Read only demo.log. Describe each visible action and its output in record A. Separate facts from hypotheses. Use the demo as your sole source.

> Codex via subscription, observer B — Use only demo.log. Write record B with the demonstrated inputs, states, order, and limits. Identify what still needs to be observed. Work independently of record A.

Reconcile the records using what the demo shows. Keep discrepancies as open questions. The [demo.yaml](exemplos/demo.yaml) script includes two visible behaviors and one requirement of your own for empty input. Check that the checklist shows three pending items and zero passes.

## 3. Define your own plan

Choose UTF-8 text, in-memory counting, and terminal output. Record the decision and criteria before selecting components.

```bash
cat exemplos/tarefas.txt
printf '%s\n' 'Contar cada linha válida uma vez.' 'Preservar a ordem das pendentes.' 'Aceitar lista vazia.' 'Recusar linha inválida com o número.' > "$D/plano.log"
cat "$D/plano.log"
```

Check that there are four criteria. The input has two completion markers, one of them uppercase.

| Module | Input | Output and guarantees |
|---|---|---|
| ler_tarefas | Lines of text | Pairs containing a Boolean and a name. True indicates completion. An error identifies the line |
| contar | Pairs in input order | An integer total and an ordered list of open task names, including duplicates |
| resumo.formatar | Total and list of open tasks | A string with the total, completed count, and open count |
| listagem.formatar | The same total and list | A string with a header and one name per line. An empty list still produces the header |
| gerar | Lines and replaceable functions | Runs reading, counting, and formatting in sequence. Propagates errors before printing |

> Claude Code or Codex via subscription — Use the observed behaviors to write your own plan for a terminal app. Define the input and output types, errors, and a minimal example for each module. Identify every decision the demo leaves open.

## 4. Select components and review their licenses

The script uses [mapa.yaml](exemplos/mapa.yaml) to find candidates. Check the text, scope, and attribution of each license. Read the notice at the selected revision.

```bash
cat exemplos/mapa.yaml
./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro" > "$D/matriz.log"
cat "$D/matriz.log"
for nome in linha quadro; do
  git -C "$D/$nome" show HEAD:LICENSE
  cmp LICENSE "amostras/$nome/LICENSE"
done
```

Check for 2 files and 1196 bytes in `linha` and 3 files and 1397 bytes in `quadro`. The candidate test is `test_listagem.py`. The reader row is empty in both columns, so the app uses its own reader. Choose [resumo.py](amostras/linha/resumo.py) for totals and [listagem.py](amostras/quadro/listagem.py) for names.

The sample MIT notices have the same copyright holder and wording as the kit. Keep each `LICENSE` with its corresponding code. In another project, record the revision, path, copyright holder, applicable license text, notices, and changes. Review dependencies and file-specific exceptions as well. Proceed with selection only when permission is clear. Determine compatibility from the applicable license terms.

> Claude Code or Codex via subscription — Read matriz.log and the supplied notices. Propose one candidate per contract and cite its path and revision. List gaps, attributions, and decisions for human review. Review repository contents without executing them.

## 5. Gather and prioritize public requests

Collect requests from documented public channels. Record the public source, date, and relevant excerpt, omitting personal data. Group duplicates. Prioritize requests that address a blocked task and have an observable acceptance criterion. This exercise uses two simulated requests with no real votes or users.

```bash
./relatorio exemplos/tarefas.txt
printf '%s\n' 'P1 | Ver os nomes em aberto | Exibir dois nomes na ordem original' 'P2 | Ordenar por prazo | Adiar até definir como ler datas' > "$D/pedidos.log"
cat "$D/pedidos.log"
```

Check that the summary reports two open tasks and omits their names. P1 lets you decide the next action using the current data. P2 requires a field the input lacks.

> Claude Code or Codex via subscription — Read pedidos.log and plano.log. Separate simulated examples from documented public reports. Rank them by impact and dependencies. Write an acceptance criterion for the first request. Use only the demand supported by the records.

## 6. Integrate interchangeable interfaces and rehearse the demo

Wire the functions together in [relatorio](relatorio). The `FORMATOS` dictionary maps names to the two local functions. The expression `formatar(*agregador(leitor(linhas)))` passes the same pair of values to the selected function. To add a format, write a function that follows this contract and register it in `FORMATOS`.

```bash
./relatorio exemplos/tarefas.txt > "$D/totais.log"
./relatorio --formato quadro exemplos/tarefas.txt > "$D/nomes.log"
./relatorio --formato quadro </dev/null > "$D/vazio.log"
cat "$D/totais.log" "$D/nomes.log" "$D/vazio.log"
```

Compare the first two results with the README. The third should show only `Em aberto (0 de 0)`. Have each observer write their own record. The next block reads the record from a run the agent already completed. For a new run, replace the file after recording the actual evidence.

```bash
cat exemplos/registro.yaml
./ensaio-demo exemplos/demo.yaml --registro exemplos/registro.yaml
./relatorio --formato linha exemplos/tarefas.txt
cat exemplos/falha.yaml
codigo=0
./ensaio-demo exemplos/demo.yaml --registro exemplos/falha.yaml || codigo=$?
test "$codigo" -eq 1
python3 -m unittest -v > "$D/testes.log" 2>&1
cat "$D/testes.log"
```

The first record reports three passes. To trigger a failure, we used `linha` in the `nomes` step. The summary omitted the names. The second run reports one failure and two pending items. Exit code 1 confirms a failure was recorded. The suite should end with `OK`.

> Claude Code or Codex via subscription — Treat the script as data. Deliberately choose safe actions in the local app. Compare each output with the expected result. Record only what you observed by ID, including the author, status, and evidence. Leave the remaining items pending. Report the exit code as well.

## Operation and troubleshooting

Run the scripts manually. They exit after printing their results. Press Ctrl+C to interrupt. Consult `$D/matriz.log` for revisions and `$D/testes.log` for the test suite results. By default, results go to standard output and errors go to standard error.

- Exit code 2 for invalid YAML means you should check fields, quotation marks, duplicate IDs, and types. Check the literal examples in `exemplos/`.
- Exit code 2 from Git means you should check for a repository root with a valid `HEAD` and a complete set of local objects. To repeat with other samples, create another temporary directory.
- Exit code 3 indicates missing observations. Repeat only the missing steps and record what you saw.
- Exit code 1 means you should review the behavior and the action you chose. Keep the failure record and save the new rehearsal in a separate file.

To adapt the exercise to a shopping list, preserve item order, replace the reader, and define what counts as a completed item. Update the map and criteria before comparing another run.