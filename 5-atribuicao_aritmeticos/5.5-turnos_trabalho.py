#  Criando as variáveis
total_componentes = 255
OPERADORES = 4

# Calculando a quantidade por operador e a sobra de componentes
qtd_operador = total_componentes // OPERADORES
sobra_componentes = total_componentes % OPERADORES

# Apresentando  o resultado ao operador
print(f"Cada operador processará: {qtd_operador} componentes")
print(f"Sobra dos lote: {sobra_componentes} componentes")
