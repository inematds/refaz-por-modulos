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
