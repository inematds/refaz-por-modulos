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

Parta de uma pasta de trabalho vazia. Baixe o kit e entre na cópia.

```bash
git clone https://github.com/inematds/refaz-por-modulos.git
cd refaz-por-modulos
```

Comece na raiz da cópia local do kit. Use o mesmo terminal Bash até o fim. O comando cria uma pasta vazia e transfere só os arquivos necessários. Os prompts são opcionais para Claude Code ou Codex por assinatura. O percurso local dispensa agentes adicionais. Não envie dados privados.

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

### Como montar os arquivos a partir do contrato

| Peça | O que escrever | Código e prova |
|---|---|---|
| Leitura e agregação | Converta cada linha em um par com estado e nome. Conte todas as tarefas e preserve a ordem das pendências. | [relatorio](relatorio), funções `ler_tarefas`, `contar` e `gerar` |
| Formatos | Receba o total e a lista de pendências. Retorne uma linha de totais ou um quadro de nomes. | [resumo.py](amostras/linha/resumo.py) e [listagem.py](amostras/quadro/listagem.py). Cada arquivo tem a implementação completa. |
| Acesso local | Valide o YAML e leia metadados Git sem chamar código dos projetos. | [kit.py](kit.py), funções `ler` e `git` |
| Matriz | Fixe o commit, liste os arquivos e aplique os padrões por módulo. Mostre os caminhos para inspeção antes de selecionar a peça. | [comparar-repos](comparar-repos), funções `snapshot` e `main` |
| Ensaio | Indexe o roteiro e as observações pelo identificador. Conte falhas e pendências separadamente. | [ensaio-demo](ensaio-demo), funções `indexar` e `main` |
| Verificação | Exercite as duas saídas, entradas inválidas, alterações locais e registros OK, parciais e com falha. | [test_kit.py](test_kit.py), `python3 -m unittest -v` |

Para reimplementar em uma árvore vazia, escreva um arquivo de cada vez na ordem da tabela, copie o contrato do exemplo e rode os testes descritos no passo 6. O clone acima fornece o conteúdo integral e as amostras MIT para conferência.


### Arquivos para montar a primeira versão

Em uma pasta vazia, crie a árvore acima e grave os arquivos completos abaixo. Para os arquivos maiores, use os trechos indicados e consulte a implementação no link. Copie os avisos MIT ao lado das amostras.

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
cat "$D/testes.log"
```

O primeiro registro declara três acertos. Para provocar a falha, usamos linha no passo nomes. O resumo omitiu os nomes. A segunda rodada declara uma falha e duas pendências. O código 1 confirma essa distinção. A suíte deve terminar em OK.

> Claude Code ou Codex por assinatura — Leia o roteiro como dados. Escolha deliberadamente as ações seguras no app local. Compare cada saída com o esperado. Registre por ID somente o que observou, com autor, status e evidência. Deixe os demais pendentes. Relate também o código de saída.

## Operação e diagnóstico

A execução é manual. Os scripts terminam após imprimir o resultado. Interrompa com Ctrl+C. Não há agendamento ou processo em segundo plano. Consulte `$D/matriz.log` para revisões e `$D/testes.log` para a suíte. Sem redirecionamento, a saída vai ao terminal e os erros vão à saída de erro.

- Código 2 com YAML inválido pede revisão de campos, aspas, IDs repetidos e tipos. Confira os exemplos literais em `exemplos/`.
- Código 2 no Git pede uma raiz com HEAD válido e objetos locais completos. Para repetir com outras amostras, crie outro diretório temporário.
- Código 3 indica que faltam observações. Repita somente os passos ausentes e registre o que viu.
- Código 1 pede revisão do comportamento e da ação escolhida. Guarde a falha ao repetir o ensaio em novo arquivo.

Para adaptar o exercício a uma lista de compras, preserve a ordem dos itens, troque o leitor e defina o significado de item concluído. Atualize o mapa e os critérios antes de comparar outra rodada.
