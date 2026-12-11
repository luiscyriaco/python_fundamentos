# --- Resolução Desafio 2: Monitor de Estoque ---
estoque_litros = int(input("Digite a quantidade atual de fluido em estoque (L): "))

if estoque_litros <= 5:
    print("🔴 ALERTA CRÍTICO: Estoque emergencial! Faça o pedido imediatamente.")
elif estoque_litros >= 6 and estoque_litros <= 15:  # Ou: elif 6 <= estoque_litros <= 15:
    print("🟡 ATENÇÃO: Estoque baixo. Planejar compra.")
else:
    print("🟢 ESTOQUE OK: Quantidade suficiente para a produção.")