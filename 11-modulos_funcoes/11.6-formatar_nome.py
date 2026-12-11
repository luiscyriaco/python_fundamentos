# --- Resolução Desafio 2: Formatador de Nomes ---
def formatar_nome_completo(nome):
    nome_limpo = nome.strip().title()
    if len(nome_limpo) < 3:
        return "Erro: Nome muito curto."
    return nome_limpo

# Código Principal
nome_input = input("Digite seu nome completo: ")
nome_formatado = formatar_nome_completo(nome_input)

print(f"Nome registrado: {nome_formatado}")