# --- Resolução Desafio 1: Diário de Bordo ---
print("📘 --- DIÁRIO DE BORDO DO ALUNO ---")

while True:
    entrada = input("Digite a atividade realizada (ou 'SAIR' para encerrar): ").strip()
    
    if entrada.upper() == "SAIR":
        break
        
    with open("12-janelas_arquivos/12.5-diario.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(f"ATIVIDADE: {entrada}\n")
    print("🟢 Atividade salva no diário!")

print("\n📖 --- EXIBINDO DIÁRIO COMPLETO ---")
try:
    with open("12-janelas_arquivos/12.5-diario.txt", "r", encoding="utf-8") as arquivo:
        print(arquivo.read())
except FileNotFoundError:
    print("Nenhuma atividade registrada ainda.")