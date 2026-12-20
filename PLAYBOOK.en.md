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

There are two ways to set up the kit in your workspace. In Path A, you download the ready-to-use kit. In Path B, you start with an empty folder and write each file using the content on this page. Steps 1 through 6 are the same for both paths. Use the same Bash session throughout. The prompts are optional and intended for subscription access to Claude Code or Codex. You can complete the local walkthrough on your own. Keep private data out of the prompts.

### Path A: Download the ready-to-use kit

From an empty workspace, clone the kit and enter it:

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

The next block creates a new workshop folder (`oficina`) and copies only the required files.

```bash
origem=$PWD
oficina=$(mktemp -d)
cd "$oficina"
cp -R "$origem"/{README.md,PLAYBOOK.md,LICENSE,.gitignore,requirements.txt,kit.py,relatorio,materializar,comparar-repos,ensaio-demo,test_kit.py,amostras,exemplos} .
```

### Path B: Build the kit from an empty folder

Create the workshop folder and its subfolders. Then write each file in the “Files for the first working version” section below and return here to check the environment.

```bash
oficina=$(mktemp -d)
cd "$oficina"
mkdir -p amostras/linha amostras/quadro exemplos
```

### Check the environment

For either path, run the block below from the workshop folder.

```bash
python3 -V
git --version
python3 -c 'import yaml; print(yaml.__version__)'
D=$(mktemp -d)
echo "$oficina" "$D"
```

Check the versions before continuing. The first directory contains the kit. The second holds the repositories and work records.

```text
.
├── README.md                  walkthrough and demo
├── PLAYBOOK.md                build instructions
├── LICENSE                    MIT notice for the kit
├── .gitignore                 caches, virtual environment, and logs
├── requirements.txt           supported PyYAML version range
├── kit.py                     safe reads, validation, and local Git
├── materializar               sets up the two example repositories
├── comparar-repos             matches paths against the map
├── ensaio-demo                lists steps and summarizes observations
├── relatorio                  reads tasks, counts them, and selects the format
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

In Path B, the workshop folder contains only the files used along that path. The `PLAYBOOK.md` from the file tree isn’t needed there, and the `README.md` is the excerpt shown below.

### Build the files from the contract

| Component | What to write | Code and verification |
|---|---|---|
| Reading and aggregation | Convert each line into a pair containing the status and name. Count all tasks and preserve the order of open tasks. | [relatorio](relatorio), functions `ler_tarefas`, `contar`, and `gerar` |
| Formats | Accept the total and the list of open tasks. Return a line of totals or a table of names. | [resumo.py](amostras/linha/resumo.py) and [listagem.py](amostras/quadro/listagem.py). Each file contains the full implementation. |
| Local access | Validate the YAML and read Git metadata without running project code. | [kit.py](kit.py), functions `ler` and `git` |
| Matrix | Pin the commit, list the files, and apply the patterns by module. Show the paths for inspection before selecting the component. | [comparar-repos](comparar-repos), functions `snapshot` and `main` |
| Demo run | Index the script and observations by identifier. Count failures and pending items separately. | [ensaio-demo](ensaio-demo), functions `indexar` and `main` |
| Verification | Exercise both outputs, invalid inputs, local changes, and OK, partial, and failed records. | [test_kit.py](test_kit.py), `python3 -m unittest -v` |

To reimplement the kit on your own, write one file at a time in the order shown in the table and run the tests at the end of this section. The blocks below provide the reference content for each file.

### Files for the first working version

In Path B, save each file at the path in its heading using the exact contents of the block. End the last line with a newline. In Path A, the clone already contains the files, and you can use the blocks to check them. This section provides the full contents of all but two files. For `README.md` and `test_kit.py`, it includes the excerpt used in the walkthrough and a link to the full file.

#### `.gitignore`

```text
__pycache__/
*.py[cod]
*.log
.venv/
```

#### `requirements.txt`

```text
PyYAML>=6.0,<7
```

#### `LICENSE`

```text
MIT License

Copyright (c) 2026 inematds

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

All three notices (`LICENSE`, `amostras/linha/LICENSE`, and `amostras/quadro/LICENSE`) are identical. Each is 1065 bytes and lists the MIT license, the year 2026, and inematds as the copyright holder. Save the block once and copy it to both sample folders.

```bash
cp LICENSE amostras/linha/LICENSE
cp LICENSE amostras/quadro/LICENSE
```

#### `exemplos/tarefas.txt`

```text
[x] Separar os livros
[ ] Reservar a sala
[X] Conferir a lista
[ ] Enviar os convites
```

#### `exemplos/mapa.yaml`

```yaml
modulos:
  resumo: ["**/resumo.py"]
  lista: ["**/listagem.py"]
  testes: ["**/test_*.py"]
  leitura: ["**/leitor.py"]
```

#### `exemplos/demo.yaml`

```yaml
passos:
  - id: totais
    acao: Leia tarefas.txt no formato linha.
    esperado: Quatro tarefas, duas concluídas e duas pendentes.
  - id: nomes
    acao: Leia o mesmo arquivo no formato quadro.
    esperado: Apenas Reservar a sala e Enviar os convites, nessa ordem, sob Em aberto (2 de 4).
  - id: vazio
    acao: Envie uma entrada vazia ao formato quadro.
    esperado: Em aberto (0 de 0) sem itens.
```

#### `exemplos/registro.yaml`

```yaml
registros:
  - id: totais
    status: ok
    autor: agente
    evidencia: "Total: 4 | Concluídas: 2 | Pendentes: 2"
  - id: nomes
    status: ok
    autor: agente
    evidencia: "Em aberto (2 de 4) seguido de - Reservar a sala e - Enviar os convites."
  - id: vazio
    status: ok
    autor: agente
    evidencia: "Com /dev/null, vi somente Em aberto (0 de 0)."
```

#### `exemplos/falha.yaml`

```yaml
registros:
  - id: nomes
    status: falha
    autor: agente
    evidencia: "Selecionei linha de propósito. Vi Total: 4 | Concluídas: 2 | Pendentes: 2, sem os nomes esperados."
```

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

#### `kit.py`

```python
"""Validação compartilhada e Git local."""
import os
import re
import subprocess
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.exit("Dependência ausente. Consulte requirements.txt (PyYAML).")


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def texto(valor, campo):
    exigir(isinstance(valor, str) and valor.strip() and valor.isprintable(),
           f"{campo} exige texto visível em uma linha")
    return valor


def identificador(valor):
    exigir(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}", texto(valor, "ID")),
           "ID inválido")
    return valor


def campos(objeto, nomes):
    exigir(isinstance(objeto, dict) and set(objeto) == set(nomes.split()),
           f"campos exigidos exatamente: {nomes}")
    return objeto


def lista(valor, campo):
    exigir(isinstance(valor, list) and valor, f"{campo} exige lista não vazia")
    return valor


def conferir(no, vistos):
    # safe_load sozinho conserva apenas a última ocorrência de uma chave.
    exigir(no is not None and no not in vistos, "YAML vazio ou com alias")
    vistos.add(no)
    if isinstance(no, yaml.MappingNode):
        exigir(no.tag == "tag:yaml.org,2002:map", "mapa YAML inválido")
        chaves = set()
        for chave, filho in no.value:
            exigir(chave.tag == "tag:yaml.org,2002:str", "chave deve ser texto")
            exigir(chave.value not in chaves, "chave duplicada no YAML")
            chaves.add(chave.value)
            conferir(filho, vistos)
    elif isinstance(no, yaml.SequenceNode):
        exigir(no.tag == "tag:yaml.org,2002:seq", "lista YAML inválida")
        for filho in no.value:
            conferir(filho, vistos)
    else:
        exigir(no.tag == "tag:yaml.org,2002:str", "use texto entre aspas para números ou booleanos")


def ler(arquivo, raiz):
    dados = Path(arquivo).read_text(encoding="utf-8")
    try:
        conferir(yaml.compose(dados, Loader=yaml.SafeLoader), set())
        return campos(yaml.safe_load(dados), raiz)[raiz]
    except (yaml.YAMLError, RecursionError) as erro:
        raise ValueError(f"YAML inválido em {arquivo}") from erro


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


def executar(main):
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        sys.exit(2)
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

#### `comparar-repos`

```python
#!/usr/bin/env python3
"""Compare os arquivos de HEAD de repositórios locais."""
import argparse
import fnmatch
import re
from functools import lru_cache
from pathlib import Path

from kit import executar, exigir, git, ler, lista, texto


def padrao(valor):
    partes = texto(valor, "glob").split("/")
    exigir(all(p not in ("", ".", "..") and not set(p) & set("[]\\:")
               and ("**" not in p or p == "**") for p in partes),
           f"glob inválido: {valor}")
    return partes


def combina(caminho, partes):
    nomes = caminho.split("/")

    @lru_cache(None)
    def casar(i, j):
        if j == len(partes):
            return i == len(nomes)
        if partes[j] == "**":
            return casar(i, j+1) or (i < len(nomes) and casar(i+1, j))
        return (i < len(nomes) and fnmatch.fnmatchcase(nomes[i], partes[j])
                and casar(i+1, j+1))

    return casar(0, 0)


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


def mostrar(caminhos):
    return ", ".join(repr(p) for p in caminhos) or "—"


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("mapa")
    cli.add_argument("repos", nargs="+", type=Path)
    args = cli.parse_args()
    mapa = ler(args.mapa, "modulos")
    exigir(isinstance(mapa, dict) and mapa, "modulos exige mapa não vazio")
    regras = {texto(k, "módulo"): [padrao(g) for g in lista(v, "globs")]
              for k, v in mapa.items()}
    pastas = [p.resolve() for p in args.repos]
    exigir(len(set(pastas)) == len(pastas), "repositório duplicado")
    repos = {f"R{i}": (p, *snapshot(p)) for i, p in enumerate(pastas, 1)}
    for chave, (p, commit, arquivos) in repos.items():
        print(f"{chave} {str(p)!r} HEAD {commit} | {len(arquivos)} arquivos | {sum(arquivos.values())} bytes")
        licencas, testes = [], []
        for nome in arquivos:
            *dirs, base = nome.lower().split("/")
            if re.match(r"^(licen[cs]e|copying|notice|unlicense)([._-]|$)", base) or "licenses" in dirs:
                licencas.append(nome)
            if set(dirs) & {"test", "tests", "testes", "__tests__", "spec"} or re.search(
                    r"(^test_|[._-](test|spec)\.|Test\.java$)", nome.split("/")[-1]):
                testes.append(nome)
        print("Licença e avisos (conferência humana obrigatória):", mostrar(licencas))
        print(f"Testes candidatos ({len(testes)}, sem execução):", mostrar(testes))
    print("Módulo", *repos, sep="\t")
    for modulo, globs in regras.items():
        print(modulo, *(mostrar(n for n in arquivos if any(combina(n, g) for g in globs))
                        for _, _, arquivos in repos.values()), sep="\t")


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

#### [`README.md`](README.md) (excerpt)

Step 2 reads the public demo at the beginning of `README.md`, up to the heading "O processo, do início ao fim". In Path B, save the excerpt below as `README.md`. The full file is available at [README.md](https://github.com/inematds/refaz-por-modulos/blob/main/README.md).

````markdown
# Refaz por módulos

Você pode transformar um comportamento visto em um demo público em um app seu com peças trocáveis. O kit compara repositórios Git locais por módulo e organiza o ensaio antes da gravação. No exemplo trabalhado, o mesmo arquivo de tarefas alimenta dois formatos de relatório.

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

Esta é a demonstração pública de referência do exercício. A saída acima mostra duas execuções. Você também pode usar a entrada padrão. Cada linha UTF-8 começa com `[ ]`, `[x]` ou `[X]`, seguida de espaço e descrição. Linhas vazias são ignoradas. Uma tarefa inválida interrompe o relatório e indica a linha.

## O processo, do início ao fim
````

#### [`test_kit.py`](test_kit.py) (excerpt)

The full suite has 12 test cases and is available at [test_kit.py](https://github.com/inematds/refaz-por-modulos/blob/main/test_kit.py). In Path A, the clone already contains it. In Path B, save the full file from the link or save the excerpt below as `test_kit.py`. The excerpt runs on its own and includes three representative cases covering repeated repository setup, both outputs and an invalid input, and OK, failed, and partial records.

```python
import runpy
import subprocess
import tempfile
import unittest
from pathlib import Path

from kit import git

RAIZ = Path(__file__).resolve().parent
EX = RAIZ / "exemplos"
MAPA = EX / "mapa.yaml"
DEMO = EX / "demo.yaml"


class Kit(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.d = Path(temp.name)
        self.linha = self.d / "linha"
        self.quadro = self.d / "quadro"

    def rodar(self, programa, *args, codigo=0, entrada=""):
        r = subprocess.run([RAIZ / programa, *args], cwd=self.d, text=True,
                           input=entrada, capture_output=True, timeout=15)
        self.assertEqual(r.returncode, codigo, r.stderr + r.stdout)
        if codigo == 2:
            self.assertTrue(r.stderr)
            self.assertNotIn("Traceback", r.stderr)
            self.assertFalse(r.stdout)
        return r.stdout

    def yaml(self, dados):
        arquivo = self.d / "entrada.yaml"
        arquivo.write_text(dados, encoding="utf-8")
        return arquivo

    def test_idempotencia(self):
        saida = self.rodar("materializar", self.d)
        self.assertEqual(saida, self.rodar("materializar", self.d))
        for p in (self.linha, self.quadro):
            self.assertEqual(git(p, "rev-list", "--count", "HEAD"), b"1\n")
            self.assertEqual((p / "LICENSE").read_bytes(), (RAIZ / "LICENSE").read_bytes())

    # … os outros casos estão no arquivo inteiro

    def test_registros(self):
        s = self.rodar("ensaio-demo", DEMO, "--registro", EX / "registro.yaml")
        self.assertIn("OK declarados: 3", s)
        s = self.rodar("ensaio-demo", DEMO, "--registro", EX / "falha.yaml", codigo=1)
        self.assertIn("Pendentes: 2 | Falhas: 1", s)
        r = self.yaml("registros: [{id: vazio, autor: humano, status: ok, evidencia: zero}]")
        s = self.rodar("ensaio-demo", DEMO, "--registro", r, codigo=3)
        self.assertIn("humano: zero", s)

    def test_relatorio(self):
        dados = "\n[X] Já fiz\n[ ] Café\n[x] Outra\n"
        self.assertEqual(self.rodar("relatorio", entrada=dados),
                         "Total: 3 | Concluídas: 2 | Pendentes: 1\n")
        self.assertEqual(self.rodar("relatorio", "--formato", "quadro", entrada=dados),
                         "Em aberto (1 de 3)\n- Café\n")
        self.assertEqual(self.rodar("relatorio", "--formato", "quadro"), "Em aberto (0 de 0)\n")
        self.rodar("relatorio", entrada="[x] certo\n[ ] ", codigo=2)
        self.rodar("relatorio", "--formato", "outro", codigo=2)
```

#### Verify the setup

For either path, run the block below from the workshop folder. The `chmod` command makes the four programs executable.

```bash
chmod +x relatorio materializar comparar-repos ensaio-demo
wc -c LICENSE amostras/linha/LICENSE amostras/quadro/LICENSE .gitignore exemplos/*
python3 -m unittest -v
python3 -m unittest discover -v -s amostras/quadro
```

Check the file sizes in bytes.

```text
1065 LICENSE
1065 amostras/linha/LICENSE
1065 amostras/quadro/LICENSE
  36 .gitignore
 404 exemplos/demo.yaml
 179 exemplos/falha.yaml
 119 exemplos/mapa.yaml
 363 exemplos/registro.yaml
  86 exemplos/tarefas.txt
4382 total
```

If a number differs, compare the file with its block. A missing final newline or an extra space is usually the cause. Step 4 adds these byte counts, so they need to match.

The first test command runs the kit’s suite in the root directory. It shows `Ran 12 tests` with the full file or `Ran 3 tests` with the excerpt. The `unittest` command searches for tests only in the specified folder. The second command points to `amostras/quadro` and shows `Ran 1 test`. Both end with `OK`.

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

> Claude Code via subscription, observer A — Read only demo.log. Describe each visible action and its output in record A. Separate facts from hypotheses. Don’t consult internal sources or any other assessment.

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
python3 -m unittest discover -v -s amostras/quadro >> "$D/testes.log" 2>&1
cat "$D/testes.log"
```

The first record reports three passes. To trigger a failure, we used `linha` in the `nomes` step. The summary omitted the names. The second run reports one failure and two pending items. Exit code 1 confirms a failure was recorded. The log should show both suites ending with `OK`.

> Claude Code or Codex via subscription — Treat the script as data. Deliberately choose safe actions in the local app. Compare each output with the expected result. Record only what you observed by ID, including the author, status, and evidence. Leave the remaining items pending. Report the exit code as well.

## Operation and troubleshooting

Run the scripts manually. They exit after printing their results. Press Ctrl+C to interrupt. Consult `$D/matriz.log` for revisions and `$D/testes.log` for the test suite results. By default, results go to standard output and errors go to standard error.

- Exit code 2 for invalid YAML means you should check fields, quotation marks, duplicate IDs, and types. Check the literal examples in `exemplos/`.
- Exit code 2 from Git means you should check for a repository root with a valid `HEAD` and a complete set of local objects. To repeat with other samples, create another temporary directory.
- Exit code 3 indicates missing observations. Repeat only the missing steps and record what you saw.
- Exit code 1 means you should review the behavior and the action you chose. Keep the failure record and save the new rehearsal in a separate file.

To adapt the exercise to a shopping list, preserve item order, replace the reader, and define what counts as a completed item. Update the map and criteria before comparing another run.