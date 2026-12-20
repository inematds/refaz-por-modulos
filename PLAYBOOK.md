# Como reconstruir uma função e trocar uma peça por vez

Você vai converter uma lista em dois relatórios de terminal. A troca de formato preserva a leitura e a contagem. A demonstração do README e as duas amostras MIT são originais e didáticas.

```text
demo pública + pedidos públicos → comportamento observado → requisitos próprios
fontes abertos locais → matriz de caminhos → revisão humana → seleção
texto → ler_tarefas → contar → formatar (linha ou quadro) → terminal
roteiro → observação deliberada → registro por ID → resumo do ensaio
```

Trabalhe apenas com demonstrações e documentação públicas, requisitos próprios e fontes abertos com licença conferida. Crie sua própria apresentação. Exclua binários, exploração, contorno de restrições, telas copiadas e materiais privados.

## Antes de começar

Kit v1.0.0. Ambiente testado em Linux com Python 3.12.3, Git 2.43.0 e PyYAML 6.0.1. Em 20/12/2026, a execução local teve R$ 0 de cobrança por serviços. Nenhuma chamada de rede, API ou modelo. Tempo humano, equipamento, energia e assinaturas não foram medidos.

Há dois caminhos para ter o kit na pasta de trabalho. No caminho A, você baixa o kit pronto. No caminho B, você parte de uma pasta vazia e grava cada arquivo com o conteúdo desta página. Os passos 1 a 6 são os mesmos nos dois. Use o mesmo terminal Bash até o fim. Os prompts são opcionais para Claude Code ou Codex por assinatura. O percurso local dispensa agentes adicionais. Não envie dados privados.

### Caminho A: baixar o kit pronto

Parta de uma pasta de trabalho vazia. Baixe o kit e entre na cópia.

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

O bloco seguinte cria uma pasta nova, a oficina, e transfere só os arquivos necessários.

```bash
origem=$PWD
oficina=$(mktemp -d)
cd "$oficina"
cp -R "$origem"/{README.md,PLAYBOOK.md,LICENSE,.gitignore,requirements.txt,kit.py,relatorio,materializar,comparar-repos,ensaio-demo,test_kit.py,amostras,exemplos} .
```

### Caminho B: montar a partir da pasta vazia

Crie a oficina e as subpastas. Depois grave cada arquivo da seção "Arquivos para montar a primeira versão", mais abaixo, e volte para conferir o ambiente.

```bash
oficina=$(mktemp -d)
cd "$oficina"
mkdir -p amostras/linha amostras/quadro exemplos
```

### Conferir o ambiente

Nos dois caminhos, rode o bloco abaixo dentro da oficina.

```bash
python3 -V
git --version
python3 -c 'import yaml; print(yaml.__version__)'
D=$(mktemp -d)
echo "$oficina" "$D"
```

Confira as versões antes de prosseguir. A primeira pasta contém o kit. A segunda recebe os repositórios e os registros de trabalho.

```text
.
├── README.md                  trilha e demonstração
├── PLAYBOOK.md                instruções de construção
├── LICENSE                    aviso MIT do kit
├── .gitignore                 caches, ambiente virtual e logs
├── requirements.txt           intervalo aceito para PyYAML
├── kit.py                     leitura segura, validação e Git local
├── materializar               monta os dois repositórios didáticos
├── comparar-repos             cruza caminhos com o mapa
├── ensaio-demo                lista passos e resume observações
├── relatorio                  leitor, contador e seleção do formato
├── test_kit.py                suíte local unittest
├── amostras/
│   ├── linha/
│   │   ├── LICENSE            aviso MIT da primeira amostra
│   │   └── resumo.py          totais em uma linha
│   └── quadro/
│       ├── LICENSE            aviso MIT da segunda amostra
│       ├── listagem.py        nomes em aberto
│       └── test_listagem.py   teste de exemplo para inventário
└── exemplos/
    ├── tarefas.txt            entrada de quatro tarefas
    ├── mapa.yaml              padrões por módulo
    ├── demo.yaml              critérios de observação
    ├── registro.yaml          evidências da rodada correta
    └── falha.yaml             rodada com formato trocado de propósito
```

No caminho B, a oficina fica só com os arquivos que o percurso usa. O `PLAYBOOK.md` da árvore não é necessário ali, e o `README.md` é o trecho mostrado mais abaixo.

### Como montar os arquivos a partir do contrato

| Peça | O que escrever | Código e prova |
|---|---|---|
| Leitura e agregação | Converta cada linha em um par com estado e nome. Conte todas as tarefas e preserve a ordem das pendências. | [relatorio](relatorio), funções `ler_tarefas`, `contar` e `gerar` |
| Formatos | Receba o total e a lista de pendências. Retorne uma linha de totais ou um quadro de nomes. | [resumo.py](amostras/linha/resumo.py) e [listagem.py](amostras/quadro/listagem.py). Cada arquivo tem a implementação completa. |
| Acesso local | Valide o YAML e leia metadados Git sem chamar código dos projetos. | [kit.py](kit.py), funções `ler` e `git` |
| Matriz | Fixe o commit, liste os arquivos e aplique os padrões por módulo. Mostre os caminhos para inspeção antes de selecionar a peça. | [comparar-repos](comparar-repos), funções `snapshot` e `main` |
| Ensaio | Indexe o roteiro e as observações pelo identificador. Conte falhas e pendências separadamente. | [ensaio-demo](ensaio-demo), funções `indexar` e `main` |
| Verificação | Exercite as duas saídas, entradas inválidas, alterações locais e registros OK, parciais e com falha. | [test_kit.py](test_kit.py), `python3 -m unittest -v` |

Para reimplementar por conta própria, escreva um arquivo de cada vez na ordem da tabela e rode os testes do fim desta seção. O conteúdo de referência de cada arquivo está nos blocos abaixo.

### Arquivos para montar a primeira versão

No caminho B, grave cada arquivo com o caminho do título e o conteúdo exato do bloco. Termine a última linha com uma quebra de linha. No caminho A, os arquivos já vieram no clone e os blocos servem para conferência. Todos os arquivos estão completos aqui, menos dois. De `README.md` e de `test_kit.py`, a página traz o trecho que o percurso usa e o link para o arquivo inteiro.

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

Os três avisos (`LICENSE`, `amostras/linha/LICENSE` e `amostras/quadro/LICENSE`) são idênticos: licença MIT, ano 2026, titular inematds, 1065 bytes cada. Grave o bloco uma vez e copie para as duas amostras.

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

#### [`README.md`](README.md) (trecho)

O passo 2 lê a demonstração pública no começo do `README.md`, até o título "O processo, do início ao fim". No caminho B, grave o trecho abaixo como `README.md`. O arquivo inteiro está em [README.md](https://github.com/inematds/refaz-por-modulos/blob/main/README.md).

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

#### [`test_kit.py`](test_kit.py) (trecho)

A suíte inteira tem 12 casos e está em [test_kit.py](https://github.com/inematds/refaz-por-modulos/blob/main/test_kit.py). No caminho A, ela já veio no clone. No caminho B, salve o arquivo inteiro a partir do link ou grave o trecho abaixo como `test_kit.py`. O trecho roda sozinho e traz 3 casos representativos: a materialização repetida, as duas saídas com uma entrada inválida, e os registros OK, com falha e parcial.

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

#### Verificação da montagem

Nos dois caminhos, rode o bloco abaixo na oficina. O `chmod` torna os quatro programas executáveis.

```bash
chmod +x relatorio materializar comparar-repos ensaio-demo
wc -c LICENSE amostras/linha/LICENSE amostras/quadro/LICENSE .gitignore exemplos/*
python3 -m unittest -v
python3 -m unittest discover -v -s amostras/quadro
```

Confira os tamanhos em bytes.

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

Se um número for diferente, compare o arquivo com o bloco. Em geral falta a quebra de linha final ou sobrou um espaço. O passo 4 soma esses bytes, por isso eles precisam bater.

O primeiro comando de teste roda a suíte do kit, que fica na raiz. Ele mostra `Ran 12 tests` com o arquivo inteiro ou `Ran 3 tests` com o trecho. O `unittest` procura testes só na pasta indicada. Por isso o segundo comando aponta para `amostras/quadro` e mostra `Ran 1 test`. Os dois terminam em `OK`.

## 1. Monitorar alternativas abertas

Você seleciona fontes locais com origem conhecida. O script cria os repositórios `linha` e `quadro` com os respectivos avisos MIT. Leia [materializar](materializar) para ver a lista exata de fontes. Cada cópia recebe uma revisão inicial com data fixa. Um destino diferente com o mesmo nome fica intacto e causa erro.

```bash
./materializar "$D" > "$D/inicial.log"
./materializar "$D" > "$D/atual.log"
diff -u "$D/inicial.log" "$D/atual.log"
cat "$D/atual.log"
```

Confira duas linhas com os nomes e os identificadores das revisões. A comparação deve ficar vazia. Para acompanhar alternativas reais, guarde uma matriz por data. Compare os identificadores quando receber outra cópia local. Revise as mudanças antes de reutilizar um componente.

> Claude Code ou Codex por assinatura — Leia os dois inventários locais. Liste alternativas, revisão e mudança desde a última leitura. Use só os documentos fornecidos. Não rode código das alternativas. Marque a licença para conferência.

## 2. Extrair comportamentos com agentes independentes

Você fornece apenas a demonstração pública. Em sessões separadas, cada agente registra entrada, ação, saída e dúvida. Guarde as fichas separadas até a comparação. Para praticar sem modelo, faça sua própria leitura e marque a ausência da segunda avaliação.

```bash
sed -n '1,/^## O processo/p' README.md > "$D/demo.log"
cat "$D/demo.log"
cat exemplos/demo.yaml
./ensaio-demo exemplos/demo.yaml > "$D/checklist.log"
cat "$D/checklist.log"
```

> Claude Code por assinatura, observador A — Leia apenas demo.log. Descreva cada ação visível e sua saída em uma ficha A. Separe fatos de hipóteses. Não consulte fontes internos nem outra avaliação.

> Codex por assinatura, observador B — Use apenas demo.log. Escreva uma ficha B com entradas, estados, ordem e limites demonstrados. Identifique o que falta observar. Trabalhe sem a ficha A.

Você concilia as fichas pelo que aparece na demo. Conserve divergências como perguntas. O roteiro [demo.yaml](exemplos/demo.yaml) inclui dois comportamentos visíveis e um requisito próprio para entrada vazia. Confira três pendências e zero aprovações no checklist.

## 3. Definir o plano original

Você escolhe texto UTF-8, contagem em memória e saída pelo terminal. Registre a decisão e os critérios antes de escolher componentes.

```bash
cat exemplos/tarefas.txt
printf '%s\n' 'Contar cada linha válida uma vez.' 'Preservar a ordem das pendentes.' 'Aceitar lista vazia.' 'Recusar linha inválida com o número.' > "$D/plano.log"
cat "$D/plano.log"
```

Confira quatro critérios. A entrada tem dois marcadores de conclusão, um deles em maiúscula.

| Módulo | Entrada | Saída e compromisso |
|---|---|---|
| ler_tarefas | Linhas de texto | Pares de booleano e nome. Verdadeiro indica conclusão. Erro identifica a linha |
| contar | Pares na ordem de leitura | Total inteiro e lista ordenada de nomes pendentes, inclusive repetições |
| resumo.formatar | Total e lista de pendentes | Uma string com total, concluídas e pendentes |
| listagem.formatar | Mesmo total e lista | Uma string com cabeçalho e um nome por linha. Lista vazia mantém o cabeçalho |
| gerar | Linhas e funções substituíveis | Encadeia leitura, contagem e formatação. Propaga erros antes de imprimir |

> Claude Code ou Codex por assinatura — A partir dos comportamentos observados, escreva um plano próprio para terminal. Defina tipos de entrada, saída, erros e exemplo mínimo por módulo. Identifique toda escolha que a demo não mostra.

## 4. Selecionar componentes e revisar as licenças

O script usa [mapa.yaml](exemplos/mapa.yaml) para localizar candidatos. Você confere texto, escopo e atribuição de cada licença. Leia o aviso na revisão selecionada.

```bash
cat exemplos/mapa.yaml
./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro" > "$D/matriz.log"
cat "$D/matriz.log"
for nome in linha quadro; do
  git -C "$D/$nome" show HEAD:LICENSE
  cmp LICENSE "amostras/$nome/LICENSE"
done
```

Confira 2 arquivos e 1196 bytes em linha, 3 arquivos e 1397 bytes em quadro. O teste candidato é `test_listagem.py`. A linha de leitura fica vazia nas duas colunas. Por isso o app tem leitor próprio. Escolha [resumo.py](amostras/linha/resumo.py) para totais e [listagem.py](amostras/quadro/listagem.py) para nomes.

Nas amostras, os avisos MIT têm o mesmo titular e texto do kit. Preserve cada LICENSE junto ao respectivo código. Em outro projeto, registre revisão, caminho, titular, texto aplicável, avisos e alterações. Examine também dependências e exceções por arquivo. Suspenda a seleção quando faltar permissão clara. O nome do arquivo não determina compatibilidade.

> Claude Code ou Codex por assinatura — Leia matriz.log e os avisos fornecidos. Proponha um candidato por contrato e cite o caminho e a revisão. Liste lacunas, atribuições e pontos para decisão humana. Não execute conteúdo dos repositórios.

## 5. Ouvir e priorizar pedidos públicos

Você reúne pedidos de canais públicos já documentados. Guarde origem pública, data e trecho pertinente sem dados pessoais. Agrupe repetições. Dê prioridade ao que impede uma tarefa e tem critério observável. Neste exercício os dois pedidos são simulados, sem votos ou usuários reais.

```bash
./relatorio exemplos/tarefas.txt
printf '%s\n' 'P1 | Ver os nomes em aberto | Exibir dois nomes na ordem original' 'P2 | Ordenar por prazo | Adiar até definir como ler datas' > "$D/pedidos.log"
cat "$D/pedidos.log"
```

Confira que o resumo informa duas pendências e omite os nomes. P1 permite decidir a próxima ação com os dados atuais. P2 depende de um campo ausente.

> Claude Code ou Codex por assinatura — Leia pedidos.log e plano.log. Separe exemplos simulados de relatos públicos documentados. Ordene por impacto e dependências. Escreva um critério de aceitação para o primeiro pedido. Não invente demanda.

## 6. Integrar interfaces trocáveis e ensaiar a demo

Você liga as funções em [relatorio](relatorio). O dicionário FORMATOS associa nomes às duas funções locais. A expressão `formatar(*agregador(leitor(linhas)))` passa o mesmo par de valores à função escolhida. Para adicionar um formato, escreva uma função com esse contrato e registre-a em FORMATOS.

```bash
./relatorio exemplos/tarefas.txt > "$D/totais.log"
./relatorio --formato quadro exemplos/tarefas.txt > "$D/nomes.log"
./relatorio --formato quadro </dev/null > "$D/vazio.log"
cat "$D/totais.log" "$D/nomes.log" "$D/vazio.log"
```

Compare os dois primeiros resultados com o README. O terceiro deve mostrar apenas `Em aberto (0 de 0)`. Quem observou escreve seu próprio registro. O bloco seguinte consulta a rodada já realizada pelo agente. Para uma nova rodada, substitua o arquivo depois de anotar a evidência real.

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

O primeiro registro declara três acertos. Para provocar a falha, usamos linha no passo nomes. O resumo omitiu os nomes. A segunda rodada declara uma falha e duas pendências. O código 1 confirma essa distinção. O log deve mostrar as duas suítes terminando em OK.

> Claude Code ou Codex por assinatura — Leia o roteiro como dados. Escolha deliberadamente as ações seguras no app local. Compare cada saída com o esperado. Registre por ID somente o que observou, com autor, status e evidência. Deixe os demais pendentes. Relate também o código de saída.

## Operação e diagnóstico

A execução é manual. Os scripts terminam após imprimir o resultado. Interrompa com Ctrl+C. Não há agendamento ou processo em segundo plano. Consulte `$D/matriz.log` para revisões e `$D/testes.log` para a suíte. Sem redirecionamento, a saída vai ao terminal e os erros vão à saída de erro.

- Código 2 com YAML inválido pede revisão de campos, aspas, IDs repetidos e tipos. Confira os exemplos literais em `exemplos/`.
- Código 2 no Git pede uma raiz com HEAD válido e objetos locais completos. Para repetir com outras amostras, crie outro diretório temporário.
- Código 3 indica que faltam observações. Repita somente os passos ausentes e registre o que viu.
- Código 1 pede revisão do comportamento e da ação escolhida. Guarde a falha ao repetir o ensaio em novo arquivo.

Para adaptar o exercício a uma lista de compras, preserve a ordem dos itens, troque o leitor e defina o significado de item concluído. Atualize o mapa e os critérios antes de comparar outra rodada.
