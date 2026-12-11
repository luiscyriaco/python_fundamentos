# --- Resolução Desafio 1: Somador de Compras ---
precos = [12.50, 3.99, 25.00, 8.40, 15.10]

total = 0.0

for preco in precos:
    total += preco  # Acumula o valor de cada produto

media = total / len(precos)

print(f"🛒 Valor Total da Compra: R$ {total:.2f}".replace(".", ","))
print(f"📊 Preço Médio por Item: R$ {media:.2f}".replace(".", ","))