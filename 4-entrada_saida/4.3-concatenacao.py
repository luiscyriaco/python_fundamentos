numero1 = input("Digite o 1º número: ")  # Exemplo: digita 10 -> o Python guarda "10" (str)
numero2 = input("Digite o 2º número: ")  # Exemplo: digita 5  -> o Python guarda "5" (str)

resultado = numero1 + numero2

print(f"Resultado da soma: {resultado}")       # Exibe "105" e NÃO 15!
print(f"Tipo da variável: {type(resultado)}")