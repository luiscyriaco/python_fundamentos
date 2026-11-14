nome = "Mariana"
curso = "fundamentos python"
preco = 49.9
codigo_peca = 47

print("Aluna: ", nome," | Curso: ", curso.title())
print(f"Aluna: {nome} | Curso: {curso.title()}")

print(f"Valor original (ponto): R$ {preco:.2f}".replace(".",","))

print(f"Código da peça: #{codigo_peca:04d}")