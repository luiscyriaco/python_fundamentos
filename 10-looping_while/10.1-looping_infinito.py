# 🔴 CÓDIGO PERIGOSO (Loop Infinito):
# contador = 1
# while contador <= 5:
#     print(contador)
# (Faltou atualizar a variável 'contador', então ele vai imprimir '1' para sempre!)

# 🟢 CÓDIGO CORRETO (Com atualização do contador):
contador = 1
while contador <= 5:
    print(f"Número atual: {contador}")
    contador += 1  # Equivale a: contador = contador + 1

print("Laço finalizado com sucesso!")