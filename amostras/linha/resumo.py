def formatar(total, pendentes):
    return f"Total: {total} | Concluídas: {total - len(pendentes)} | Pendentes: {len(pendentes)}"
