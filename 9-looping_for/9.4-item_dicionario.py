# Criação de um dicionário com informações de um aluno
aluno = {
    "Nome": "Lucas",
    "Curso": "Python Básico",
    "Média": 8.5,
    "Situação": "Aprovado"
}

print(aluno["Nome"])
print(aluno["Curso"])
print(aluno["Média"])
print(aluno["Situação"])

print("📋 --- FICHA DO ALUNO ---")
for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
    