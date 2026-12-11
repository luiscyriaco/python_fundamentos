nome = "Mariana"
curso = "automação industrial"
preco = 49.9
codigo_peca = 7

# 1. Interpolação básica e uso de métodos de string (title() = primeira letra maiúscula)
print(f"Aluna: {nome} | Curso: {curso.title()}")

# 2. Formatação de casas decimais (:.2f = float com 2 casas)
print(f"Valor original (ponto): R$ {preco:.2f}")

# 3. Zeros à esquerda (útil para IDs e códigos industriais -> :05d = 5 dígitos)
print(f"Código da Peça: #{codigo_peca:05d}") # Saída: #00007