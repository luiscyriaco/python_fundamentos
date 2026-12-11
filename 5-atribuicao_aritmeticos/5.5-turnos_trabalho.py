# --- Resolução Desafio 2: Turnos ---
total_componentes = 255
operadores = 4

por_operador = total_componentes // operadores
sobra = total_componentes % operadores

print(f"Cada operador processará: {por_operador} componentes.")
print(f"Sombra do lote: {sobra} componentes.")