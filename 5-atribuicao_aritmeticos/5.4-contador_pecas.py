# --- Resolução Desafio 1: Contador ---
contador = 0

# Adicionando os 3 lotes de 15
contador += 15
contador += 15
contador += 15

# Removendo peças defeituosas
contador -= 4

print(f"Total de peças aprovadas na esteira: {contador}")