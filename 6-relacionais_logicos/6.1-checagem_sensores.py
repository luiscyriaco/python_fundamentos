temperatura_atual = 87.5
limite_seguranca = 80.0
pressao_atual = 100
pressao_nominal = 100

# Testes relacionais no terminal
print("Superaqueceu?", temperatura_atual > limite_seguranca) # Saída: True
print("Pressão Normal?", pressao_atual == pressao_nominal)  # Saída: True
print("Temperatura ok?", temperatura_atual <= limite_seguranca) # Saída: False