# --- Resolução Desafio 1: Calculadora de Desconto ---
def calcular_desconto(preco, percentual):
    valor_desconto = preco * (percentual / 100)
    preco_final = preco - valor_desconto
    return preco_final, valor_desconto  # Retorna dois valores juntos

# Código Principal
valor = float(input("Digite o preço do produto (R$): "))
desconto = float(input("Digite a porcentagem de desconto (%): "))

preco_com_desconto, economia = calcular_desconto(valor, desconto)

print(f"\n🏷️ Preço final com desconto: R$ {preco_com_desconto:.2f}".replace(".", ","))
print(f"💰 Você economizou: R$ {economia:.2f}".replace(".", ","))