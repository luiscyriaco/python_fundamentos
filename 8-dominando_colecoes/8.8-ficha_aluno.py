# --- Resolução Desafio 2: Ficha de Aluno e Matriz ---
nome = input("Digite o nome do aluno: ").strip()
curso = input("Digite o curso: ").strip()
media = float(input("Digite a média final: "))

aluno = {
    "nome": nome,
    "curso": curso,
    "media": media
}

notas = [
    [8.0, 7.5],  # Disciplina 1 (Bimestre 1, Bimestre 2)
    [9.0, 6.0]   # Disciplina 2 (Bimestre 1, Bimestre 2)
]

print("\n--- FICHA DO ALUNO ---")
print(f"Aluno: {aluno['nome']}")
print(f"Curso: {aluno['curso']}")
print(f"Nota da Disciplina 1 / 2º Bimestre: {notas[0][1]}")