# --- Resolução Desafio 1: Tolerância CNC ---
medida = float(input("Digite a medida do eixo (mm): "))

if medida >= 19.5 and medida <= 20.5: # ou 19.5 <= medida <= 20.5:
    print("🟢 PEÇA APROVADA: Medida dentro da tolerância.")
elif medida > 20.5:
    print("🟡 REPEÇA / RETRABALHO: Medida acima do limite. Encaminhar para novo passe.")
else:
    print("🔴 REFUGO: Medida abaixo do mínimo permitido. Peça descartada.")