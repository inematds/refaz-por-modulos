# Refaz por módulos

[![Refaz por módulos](guia/assets/banner.jpg)](https://inematds.github.io/refaz-por-modulos/guia/)

[Guia de uso](https://inematds.github.io/refaz-por-modulos/guia/) · [English](README.en.md) · [Español](README.es.md)

**Três visões disponíveis.** A trilha está no guia, o manual em [PLAYBOOK.md](PLAYBOOK.md) e o kit executável neste repositório.

🎬 Vídeos em preparação.

[Construir do zero (playbook)](PLAYBOOK.md) · [Licença MIT](LICENSE) · v1.0.0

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

Use Linux, Python 3.10+, Git 2.39+ e PyYAML 6 já disponíveis. Rode na raiz. O kit funciona localmente, sem serviços ou credenciais.

1. Você prepara duas alternativas didáticas. Execute `D=$(mktemp -d)` e `./materializar "$D"`. O script cria uma revisão Git em cada cópia temporária. Repita para conferir os mesmos identificadores.
2. Dois observadores leem a demonstração acima separadamente. Use `./ensaio-demo exemplos/demo.yaml` para comparar as anotações com os três critérios.
3. Você define o plano próprio. Confira em `cat exemplos/tarefas.txt` quais linhas devem entrar na contagem e quais nomes devem aparecer.
4. O script gera a matriz com `./comparar-repos exemplos/mapa.yaml "$D/linha" "$D/quadro"`. Você lê `cat "$D/linha/LICENSE" "$D/quadro/LICENSE"` e confere os avisos antes da seleção.
5. Você prioriza pedidos públicos com evidência. No exercício, compare o pedido simulado de ver nomes com `./relatorio exemplos/tarefas.txt`.
6. Você troca o módulo com `./relatorio --formato quadro exemplos/tarefas.txt`. O agente ou a pessoa observa a saída. Consulte o registro anterior com `./ensaio-demo exemplos/demo.yaml --registro exemplos/registro.yaml`. Rode `python3 -m unittest -v` para testar o kit e `python3 -m unittest discover -v -s amostras/quadro` para o teste da amostra.

## Como ler a matriz

Passe o YAML e uma ou mais raízes Git locais com `.git`. Cada coluna R1, R2 etc. segue a ordem dos argumentos. O mapa contém apenas `modulos`. Cada nome aponta para uma lista de padrões de caminho, chamados globs. Qualquer padrão da lista basta. Veja [o mapa](exemplos/mapa.yaml).

- Use caminhos relativos à raiz com `/`. O padrão distingue maiúsculas. `*` cobre parte de um nome, `?` cobre um caractere e `**` ocupa um segmento inteiro para zero ou mais diretórios. Use aspas. Classes entre colchetes e caminhos com `..` são inválidos.
- O script resolve HEAD, a revisão atual, e passa seu identificador a `git ls-tree -r -l -z`. Soma os bytes dos arquivos rastreados nessa revisão. Conta links pelo tamanho do texto do destino. Ignora submódulos, alterações locais e arquivos fora da revisão.
- Um traço indica que nenhum caminho casou. Os nomes indicam onde investigar. A matriz não avalia a qualidade nem comprova a função.
- A busca por nomes como LICENSE, COPYING, NOTICE e diretórios licenses aponta documentos para leitura humana. O inventário procura nomes como test_*.py, *.spec.js e pastas tests. Ambos podem omitir arquivos ou incluir candidatos irrelevantes.
- A comparação só consulta metadados. Não importa módulos dos repositórios, não roda testes deles e não baixa objetos ausentes. O app usa apenas os fontes próprios de `amostras/`. As cópias temporárias servem para inspeção.

## Como registrar o que viu

Use [o roteiro](exemplos/demo.yaml) e um arquivo novo conforme [o registro](exemplos/registro.yaml). Cada passo tem `id`, `acao` e `esperado`. Cada observação tem o mesmo `id`, `autor` (humano ou agente), `status` (ok ou falha) e `evidencia` visível. Registre a saída concreta. Omita passos ainda sem observação. Sem observações, gere apenas o checklist.

Os IDs têm de 1 a 64 caracteres. Começam com letra ASCII ou dígito e aceitam também hífen e sublinhado depois. Use valores de texto em uma linha. Coloque números e booleanos entre aspas. O leitor usa PyYAML safe_load e rejeita chaves repetidas, campos extras, aliases e listas vazias. Não execute comandos vindos de um YAML. O ensaio exibe texto e resume declarações. Ele não confirma a veracidade da evidência.

| Código | Significado |
|---|---|
| 0 | Comando concluído. No ensaio, checklist gerado ou todos os passos declarados OK com registro |
| 1 | Pelo menos uma falha declarada, mesmo com pendências |
| 2 | Entrada inválida, problema de arquivo ou erro do Git |
| 3 | Registro parcial sem falhas declaradas |

Para reproduzir a falha intencional, peça nomes e use `--formato linha`. Consulte `./ensaio-demo exemplos/demo.yaml --registro exemplos/falha.yaml`. A saída mostra uma falha e duas pendências.

Ensaio com interação por voz: [teste-voz-sozinho](https://inematds.github.io/teste-voz-sozinho/guia/).

Documentação dos formatos: [Git ls-tree](https://git-scm.com/docs/git-ls-tree), [PyYAML](https://pyyaml.org/wiki/PyYAMLDocumentation) e [Licença MIT](https://opensource.org/license/mit).
