# Cómo reconstruir una función y sustituir un componente a la vez

Vas a convertir una lista en dos informes de terminal. El cambio de formato conserva la lectura y el recuento. La demostración del README y las dos muestras con licencia MIT son originales y didácticas.

```text
demo pública + solicitudes públicas → comportamiento observado → requisitos propios
código abierto local → matriz de rutas → revisión humana → selección
texto → ler_tarefas → contar → formatar (linha o quadro) → terminal
guion → observación deliberada → registro por ID → resumen del ensayo
```

Trabaja solo con demostraciones y documentación públicas, requisitos propios y código abierto cuya licencia hayas comprobado. Crea tu propia presentación. Excluye binarios, explotación, elusión de restricciones, pantallas copiadas y materiales privados.

## Antes de empezar

Kit v1.0.0. Entorno probado en Linux con Python 3.12.3, Git 2.43.0 y PyYAML 6.0.1. El 20/12/2026, la ejecución local tuvo un costo de R$ 0 en servicios. No se hicieron llamadas a la red, a ninguna API ni a ningún modelo. No se midieron el tiempo de trabajo, el uso de equipos, el consumo de energía ni las suscripciones.

Hay dos rutas para tener el kit en la carpeta de trabajo. En la ruta A, descarga el kit listo para usar. En la ruta B, empieza con una carpeta vacía y guarda cada archivo con el contenido de esta página. Los pasos 1 a 6 son los mismos en ambas rutas. Usa la misma terminal Bash hasta el final. Los prompts son opcionales y se pueden usar con Claude Code o Codex mediante suscripción. El recorrido local se puede completar sin agentes adicionales. No envíes datos privados.

### Ruta A: descargar el kit listo para usar

Empieza en una carpeta de trabajo vacía. Descarga el kit y entra en la copia.

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

El siguiente bloque crea una carpeta de trabajo nueva, llamada «oficina», y copia solo los archivos necesarios.

```bash
origem=$PWD
oficina=$(mktemp -d)
cd "$oficina"
cp -R "$origem"/{README.md,PLAYBOOK.md,LICENSE,.gitignore,requirements.txt,kit.py,relatorio,materializar,comparar-repos,ensaio-demo,test_kit.py,amostras,exemplos} .
```

### Ruta B: montar el kit desde una carpeta vacía

Crea la carpeta de trabajo y las subcarpetas. Luego guarda cada archivo de la sección «Archivos para montar la primera versión», más abajo, y vuelve para comprobar el entorno.

```bash
oficina=$(mktemp -d)
cd "$oficina"
mkdir -p amostras/linha amostras/quadro exemplos
```

### Comprobar el entorno

En ambas rutas, ejecuta el siguiente bloque dentro de la carpeta de trabajo.

```bash
python3 -V
git --version
python3 -c 'import yaml; print(yaml.__version__)'
D=$(mktemp -d)
echo "$oficina" "$D"
```

Comprueba las versiones antes de seguir. La primera carpeta contiene el kit. La segunda aloja los repositorios y los registros de trabajo.

```text
.
├── README.md                  recorrido y demostración
├── PLAYBOOK.md                instrucciones de construcción
├── LICENSE                    aviso MIT del kit
├── .gitignore                 cachés, entorno virtual y registros
├── requirements.txt           intervalo de versiones admitidas de PyYAML
├── kit.py                     lectura segura, validación y Git local
├── materializar               monta los dos repositorios didácticos
├── comparar-repos             coteja las rutas con el mapa
├── ensaio-demo                enumera los pasos y resume las observaciones
├── relatorio                  lectura, conteo y selección del formato
├── test_kit.py                suite local de unittest
├── amostras/
│   ├── linha/
│   │   ├── LICENSE            aviso MIT de la primera muestra
│   │   └── resumo.py          totales en una línea
│   └── quadro/
│       ├── LICENSE            aviso MIT de la segunda muestra
│       ├── listagem.py        nombres de las tareas pendientes
│       └── test_listagem.py   prueba de ejemplo para el inventario
└── exemplos/
    ├── tarefas.txt            entrada de cuatro tareas
    ├── mapa.yaml              patrones por módulo
    ├── demo.yaml              criterios de observación
    ├── registro.yaml          evidencia de la ejecución correcta
    └── falha.yaml             ejecución con el formato cambiado a propósito
```

En la ruta B, la carpeta de trabajo contiene solo los archivos que usas en ese recorrido. El `PLAYBOOK.md` del árbol de archivos no hace falta ahí, y el `README.md` es el fragmento que se muestra más abajo.

### Cómo montar los archivos a partir del contrato

| Pieza | Qué escribir | Código y prueba |
|---|---|---|
| Lectura y agregación | Convierte cada línea en un par con estado y nombre. Cuenta todas las tareas y conserva el orden de las pendientes. | [relatorio](relatorio), funciones `ler_tarefas`, `contar` y `gerar` |
| Formatos | Recibe el total y la lista de tareas pendientes. Devuelve una línea de totales o un cuadro de nombres. | [resumo.py](amostras/linha/resumo.py) y [listagem.py](amostras/quadro/listagem.py). Cada archivo tiene la implementación completa. |
| Acceso local | Valida el YAML y lee los metadatos de Git sin ejecutar código de los proyectos. | [kit.py](kit.py), funciones `ler` y `git` |
| Matriz | Fija el commit, enumera los archivos y aplica los patrones por módulo. Muestra las rutas para que se puedan revisar antes de seleccionar la pieza. | [comparar-repos](comparar-repos), funciones `snapshot` y `main` |
| Ensayo | Indexa el guion y las observaciones por identificador. Cuenta los fallos y los pendientes por separado. | [ensaio-demo](ensaio-demo), funciones `indexar` y `main` |
| Verificación | Prueba las dos salidas, las entradas inválidas, los cambios locales y los registros correctos, parciales y con fallos. | [test_kit.py](test_kit.py), `python3 -m unittest -v` |

Para reimplementar el kit por tu cuenta, escribe un archivo a la vez en el orden de la tabla y ejecuta las pruebas del final de esta sección. El contenido de referencia de cada archivo está en los bloques de abajo.

### Archivos para montar la primera versión

En la ruta B, guarda cada archivo con la ruta que indica el título y el contenido exacto del bloque. Termina la última línea con un salto de línea. En la ruta A, los archivos ya vienen en la copia clonada y los bloques sirven para comprobarlos. Aquí están completos todos los archivos salvo dos. Para `README.md` y `test_kit.py`, la página incluye el fragmento que usa el recorrido y el enlace al archivo completo.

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

Los tres avisos (`LICENSE`, `amostras/linha/LICENSE` y `amostras/quadro/LICENSE`) son idénticos y tienen 1065 bytes cada uno. Indican la licencia MIT, el año 2026 y el titular inematds. Guarda el bloque una vez y cópialo en las dos muestras.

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

#### [`README.md`](README.md) (fragmento)

El paso 2 lee la demostración pública al inicio de `README.md`, hasta el título "O processo, do início ao fim". En la ruta B, guarda el fragmento de abajo como `README.md`. El archivo completo está en [README.md](https://github.com/inematds/refaz-por-modulos/blob/main/README.md).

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

#### [`test_kit.py`](test_kit.py) (fragmento)

La suite completa tiene 12 casos y está en [test_kit.py](https://github.com/inematds/refaz-por-modulos/blob/main/test_kit.py). En la ruta A, ya viene en la copia clonada. En la ruta B, guarda el archivo completo desde el enlace o guarda el fragmento de abajo como `test_kit.py`. El fragmento se ejecuta por sí solo e incluye tres casos representativos. Prueba la materialización repetida, las dos salidas con una entrada inválida y los registros correctos, con fallo y parciales.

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

#### Verificación del montaje

En ambas rutas, ejecuta el siguiente bloque en la carpeta de trabajo. El comando `chmod` hace ejecutables los cuatro programas.

```bash
chmod +x relatorio materializar comparar-repos ensaio-demo
wc -c LICENSE amostras/linha/LICENSE amostras/quadro/LICENSE .gitignore exemplos/*
python3 -m unittest -v
python3 -m unittest discover -v -s amostras/quadro
```

Comprueba los tamaños en bytes.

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

Si algún número difiere, compara el archivo con el bloque. Por lo general, falta el salto de línea final o sobra un espacio. El paso 4 suma estos bytes, así que los tamaños deben coincidir.

El primer comando de prueba ejecuta la suite del kit, que está en la raíz. Muestra `Ran 12 tests` con el archivo completo o `Ran 3 tests` con el fragmento. `unittest` busca pruebas solo en la carpeta indicada. Por eso, el segundo comando apunta a `amostras/quadro` y muestra `Ran 1 test`. Ambos terminan con `OK`.

## 1. Hacer seguimiento de alternativas abiertas

Selecciona código fuente local de origen conocido. El script crea los repositorios `linha` y `quadro` con sus respectivos avisos de licencia MIT. Consulta la lista exacta de archivos fuente en [materializar](materializar). Cada copia recibe una revisión inicial con fecha fija. Si ya existe un destino distinto con el mismo nombre, el script lo deja intacto y devuelve un error.

```bash
./materializar "$D" > "$D/inicial.log"
./materializar "$D" > "$D/atual.log"
diff -u "$D/inicial.log" "$D/atual.log"
cat "$D/atual.log"
```

Comprueba que aparecen dos líneas con los nombres y los identificadores de las revisiones. La comparación debe quedar vacía. Para hacer seguimiento de alternativas reales, guarda una matriz por fecha. Compara los identificadores cuando recibas otra copia local. Revisa los cambios antes de reutilizar un componente.

> Claude Code o Codex mediante suscripción. Lee los dos inventarios locales. Enumera las alternativas, sus revisiones y los cambios desde la última lectura. Usa solo los documentos proporcionados. Evita ejecutar el código de las alternativas. Señala la licencia para su comprobación.

## 2. Extraer comportamientos con agentes independientes

Proporciona solo la demostración pública. En sesiones separadas, cada agente registra la entrada, la acción, la salida y las dudas. Mantén las fichas separadas hasta compararlas. Para practicar sin un modelo, haz tu propia lectura e indica que falta la segunda evaluación.

```bash
sed -n '1,/^## O processo/p' README.md > "$D/demo.log"
cat "$D/demo.log"
cat exemplos/demo.yaml
./ensaio-demo exemplos/demo.yaml > "$D/checklist.log"
cat "$D/checklist.log"
```

> Claude Code mediante suscripción, observador A. Lee solo `demo.log`. Describe cada acción visible y su salida en una ficha A. Separa los hechos de las hipótesis. Limita tu evaluación al archivo indicado.

> Codex mediante suscripción, observador B. Usa solo `demo.log`. Escribe una ficha B con las entradas, los estados, el orden y los límites que muestra la demostración. Identifica qué falta observar. Trabaja de forma independiente de la ficha A.

Contrasta las fichas con lo que aparece en la demostración. Conserva las discrepancias como preguntas. El guion incluye dos comportamientos visibles y un requisito propio para la entrada vacía. Comprueba que la lista de verificación muestra tres elementos pendientes y cero aprobados. [demo.yaml](exemplos/demo.yaml)

## 3. Definir el plan original

Elige texto UTF-8, recuento en memoria y salida por terminal. Registra la decisión y los criterios antes de elegir los componentes.

```bash
cat exemplos/tarefas.txt
printf '%s\n' 'Contar cada linha válida uma vez.' 'Preservar a ordem das pendentes.' 'Aceitar lista vazia.' 'Recusar linha inválida com o número.' > "$D/plano.log"
cat "$D/plano.log"
```

Comprueba que hay cuatro criterios. La entrada contiene dos marcas de finalización, una de ellas en mayúscula.

| Módulo | Entrada | Salida y garantías |
|---|---|---|
| ler_tarefas | Líneas de texto | Pares formados por un valor booleano y un nombre. El valor verdadero indica que la tarea está completada. Cada error identifica la línea |
| contar | Pares en orden de lectura | Total entero y lista de nombres de tareas pendientes en el orden original, incluidas las repeticiones |
| resumo.formatar | Total y lista de tareas pendientes | Una cadena con el total y las cantidades de tareas completadas y pendientes |
| listagem.formatar | El mismo total y la misma lista | Una cadena con un encabezado y un nombre por línea. La lista vacía conserva el encabezado |
| gerar | Líneas y funciones sustituibles | Encadena la lectura, el recuento y el formateo. Propaga los errores antes de imprimir |

> Claude Code o Codex mediante suscripción. A partir de los comportamientos observados, escribe un plan propio para terminal. Define los tipos de entrada y de salida, los errores y un ejemplo mínimo por módulo. Identifica las decisiones que quedan fuera de lo que muestra la demostración.

## 4. Seleccionar componentes y revisar las licencias

El script localiza los candidatos mediante el mapa. Comprueba el texto, el alcance y la atribución de cada licencia. Lee el aviso en la revisión seleccionada. [mapa.yaml](exemplos/mapa.yaml)

```bash
cat exemplos/mapa.yaml
./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro" > "$D/matriz.log"
cat "$D/matriz.log"
for nome in linha quadro; do
  git -C "$D/$nome" show HEAD:LICENSE
  cmp LICENSE "amostras/$nome/LICENSE"
done
```

Comprueba que `linha` contiene 2 archivos y 1196 bytes, y que `quadro` contiene 3 archivos y 1397 bytes. La prueba candidata es `test_listagem.py`. La fila correspondiente a la lectura queda vacía en ambas columnas. Por eso la aplicación tiene su propio lector. Elige `resumo.py` para los totales y `listagem.py` para los nombres. [resumo.py](amostras/linha/resumo.py), [listagem.py](amostras/quadro/listagem.py)

En las muestras, los avisos de licencia MIT tienen el mismo titular y el mismo texto que el kit. Conserva cada archivo `LICENSE` junto a su código. En otro proyecto, registra la revisión, la ruta, el titular, el texto aplicable, los avisos y los cambios. Examina también las dependencias y las excepciones de cada archivo. Suspende la selección si falta un permiso claro. Comprueba la compatibilidad en el texto de las licencias.

> Claude Code o Codex mediante suscripción. Lee `matriz.log` y los avisos proporcionados. Propón un candidato por contrato y cita la ruta y la revisión. Enumera las carencias, las atribuciones y los puntos que requieren una decisión humana. Limítate a leer el contenido de los repositorios.

## 5. Escuchar y priorizar las solicitudes públicas

Reúne solicitudes de canales públicos ya documentados. Guarda el origen público, la fecha y el fragmento pertinente sin incluir datos personales. Agrupa las solicitudes repetidas. Da prioridad a lo que bloquea una tarea y tiene un criterio observable. En este ejercicio, las dos solicitudes son simuladas y carecen de votos o usuarios reales.

```bash
./relatorio exemplos/tarefas.txt
printf '%s\n' 'P1 | Ver os nomes em aberto | Exibir dois nomes na ordem original' 'P2 | Ordenar por prazo | Adiar até definir como ler datas' > "$D/pedidos.log"
cat "$D/pedidos.log"
```

Comprueba que el resumen indica dos tareas pendientes y omite sus nombres. P1 permite decidir el siguiente paso con los datos actuales. P2 requiere un campo que aún falta.

> Claude Code o Codex mediante suscripción. Lee `pedidos.log` y `plano.log`. Distingue los ejemplos simulados de las solicitudes públicas documentadas. Ordénalos por impacto y dependencias. Escribe un criterio de aceptación para la primera solicitud. Basa la priorización en las solicitudes disponibles.

## 6. Integrar interfaces intercambiables y ensayar la demostración

Conecta las funciones en el programa `relatorio`. El diccionario `FORMATOS` asocia nombres con las dos funciones locales. La expresión `formatar(*agregador(leitor(linhas)))` pasa el mismo par de valores a la función elegida. Para añadir un formato, escribe una función que cumpla ese contrato y regístrala en `FORMATOS`. [relatorio](relatorio)

```bash
./relatorio exemplos/tarefas.txt > "$D/totais.log"
./relatorio --formato quadro exemplos/tarefas.txt > "$D/nomes.log"
./relatorio --formato quadro </dev/null > "$D/vazio.log"
cat "$D/totais.log" "$D/nomes.log" "$D/vazio.log"
```

Compara los dos primeros resultados con el README. El tercero debe mostrar solo `Em aberto (0 de 0)`. Cada observador escribe su propio registro. El siguiente bloque consulta la ronda que ya realizó el agente. Para una nueva ronda, sustituye el archivo después de anotar las pruebas de lo que observaste.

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

El primer registro indica tres aciertos. Para provocar el fallo, usamos `linha` en el paso `nomes`. El resumen omitió los nombres. La segunda ronda indica un fallo y dos elementos pendientes. El código 1 confirma esa distinción. El log debe mostrar que los dos conjuntos de pruebas terminan con `OK`.

> Claude Code o Codex mediante suscripción. Lee el guion como datos. Elige deliberadamente las acciones seguras en la aplicación local. Compara cada salida con el resultado esperado. Registra por ID solo lo que observaste e incluye el autor, el estado y la evidencia. Deja los demás elementos pendientes. Indica también el código de salida.

## Operación y diagnóstico

La ejecución es manual. Los scripts terminan después de imprimir el resultado. Puedes interrumpirlos con Ctrl+C. Todo se ejecuta en primer plano y bajo demanda. Consulta `$D/matriz.log` para ver las revisiones y `$D/testes.log` para ver el resultado de las pruebas. Sin redirección, los resultados aparecen en la terminal y los mensajes de error van a la salida de error.

- El código 2 con YAML no válido indica que debes revisar los campos, las comillas, los IDs repetidos y los tipos. Consulta los ejemplos literales en `exemplos/`.
- El código 2 en Git indica que debes usar la raíz de un repositorio con un `HEAD` válido y todos los objetos disponibles localmente. Para repetir el ejercicio con otras muestras, crea otro directorio temporal.
- El código 3 indica que faltan observaciones. Repite solo los pasos pendientes y registra lo que viste.
- El código 1 indica que debes revisar el comportamiento y la acción elegida. Conserva el registro del fallo cuando repitas el ensayo en un archivo nuevo.

Para adaptar el ejercicio a una lista de la compra, conserva el orden de los artículos, sustituye el lector y define qué significa que un artículo esté completado. Actualiza el mapa y los criterios antes de comparar otra ronda.