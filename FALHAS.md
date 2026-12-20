# Falhas corrigidas

| Data | O que quebrou | Menor correção | Tipo |
|---|---|---|---|
| 20/12/2026 | O guia em EN e ES traduzia nomes de tarefas e de arquivo que o kit imprime em português, e uma frase do pedido de exemplo mudou de sentido. | Manter literal o que a saída do kit mostra, com a tradução entre parênteses uma vez; conferência por idioma antes de publicar. | prompt |
| 20/12/2026 | O playbook não montava o kit a partir da pasta vazia: faltavam arquivos curtos e a suíte, e o teste da amostra ficava fora do comando. | Blocos gerados dos arquivos reais, dois caminhos (clone ou pasta vazia) e teste do aluno que monta só com os blocos da página. | prompt |
| 20/12/2026 | O primeiro guia demonstrava duas trocas fora do exemplo do kit. | Usar o mesmo arquivo de tarefas, os dois formatos reais e o registro do ensaio. | prompt |
