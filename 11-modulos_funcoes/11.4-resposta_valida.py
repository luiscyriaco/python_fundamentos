# 1. Função que recebe um número e devolve o texto formatado em Reais
def formatar_reais(valor):
    return f"R$ {valor:.2f}".replace(".",",")

# 2. Uso no código principal:
preco_camisa = 59.9
preco_tenis = 199.5

print("Preço da Camisa:", formatar_reais(preco_camisa))
print("Preço do Tênis:", formatar_reais(preco_tenis))