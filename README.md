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

## Quanto custa

O guia e o kit são gratuitos e abertos. Os programas rodam no seu computador, sem cobrança por uso. A IA é opcional: para usar os pedidos prontos, você precisa ter uma assinatura do Claude Code ou do Codex. Confira o preço no site oficial.

- **🧠 IA:** Se você quiser, lê a demonstração, escreve o plano, sugere peças, prioriza o que os usuários do app pedem e ajuda no ensaio. Isso gasta o limite do seu plano.
- **⚙️ Programa, sem IA:** Compara as cópias locais dos projetos, gera os relatórios, monta a lista do ensaio e roda os testes. Não gasta IA.

## O que vem no kit

Este kit serve para você comparar projetos abertos, trocar uma peça do app sem refazer o resto e conferir a demonstração antes de gravar. Para isso, você recebe:

**As peças principais**

- **[Comparador de projetos](comparar-repos)**: mostra numa tabela quais arquivos de cada projeto combinam com as peças procuradas e aponta licenças e testes a conferir.
- **[Mapa de peças](exemplos/mapa.yaml)**: diz ao comparador que nomes de arquivo procurar para cada peça; você troca os nomes pelos do seu caso.
- **[Lista de conferência do ensaio](ensaio-demo)**: transforma seu roteiro em lista de passos e soma os acertos, as falhas e as pendências que você anotou.
- **[App de exemplo com peça trocável](relatorio)**: lê uma lista de tarefas e mostra os totais ou os nomes em aberto, conforme o formato escolhido.
- **[Duas peças de saída](amostras)**: recebem os mesmos dados e montam textos diferentes: uma linha de totais ou um quadro de nomes.

**O que vem junto**

- **[Playbook com pedidos para a IA](PLAYBOOK.md)**: ensina a montar o kit desde a pasta vazia e traz sete pedidos prontos para orientar a IA em cada etapa.
- **[Roteiro de ensaio e registros](exemplos)**: mostram como escrever cada passo e anotar o que foi visto, com uma rodada certa e outra com falha proposital.
- **[Lista de tarefas inventada](exemplos/tarefas.txt)**: traz quatro tarefas fictícias para você testar o app sem usar dados pessoais.
- **[Criador de projetos de treino](materializar)**: cria dois pequenos projetos com histórico Git, prontos para você praticar a comparação.
- **[Testes do kit](test_kit.py)**: conferem os programas do kit com casos certos e errados, como lista inválida e registro incompleto.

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
