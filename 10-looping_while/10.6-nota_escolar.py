# --- Resolução Desafio 2: Validador de Nota Escolar ---
while True:
    nota = float(input("Digite a nota do aluno (0 a 10): "))
    
    if nota < 0 or nota > 10:
        print("❌ Nota inválida! A nota deve ser entre 0 e 10.\n")
        continue  # Pula para o início do laço para pedir novamente
        
    print(f"🟢 Nota {nota:.1f} registrada com sucesso!")
    break  # Encerra o laço após a nota válida