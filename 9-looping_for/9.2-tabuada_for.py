# 🔢 Exemplo Prático 2: Gerador de Tabuada

numero = int(input("Digite um número para ver a tabuada: "))

print(f"\n✨ --- TABUADA DO {numero} ---")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i:2d} = {resultado}")
