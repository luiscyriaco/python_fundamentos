boletim = [
    [8.0, 7.5, 9.0],  # Aluno 0
    [5.5, 6.0, 6.5],  # Aluno 1
    [10.0, 9.5, 9.0]  # Aluno 2
]

for i, linha in enumerate(boletim, start=1):
    print(f"\nNotas do Aluno {i}:")
    for nota in linha:
        print(f"  └─ Nota: {nota}")