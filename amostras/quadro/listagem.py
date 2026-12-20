def formatar(total, pendentes):
    linhas = [f"Em aberto ({len(pendentes)} de {total})"]
    return "\n".join(linhas + [f"- {nome}" for nome in pendentes])
