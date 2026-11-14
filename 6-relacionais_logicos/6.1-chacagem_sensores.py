#  Criação variáveis válidas
temperatura_atual = 87.5
LIMITE_SEGURANCA = 80.0
pressao_atual = 100
PRESSAO_NOMINAL = 100

# Teste relacional no terminal
print("Superaqueceu? ", temperatura_atual > LIMITE_SEGURANCA)
print("Pressão Normal? ", pressao_atual == PRESSAO_NOMINAL)
print("Temperatura OK? ", temperatura_atual <= LIMITE_SEGURANCA)