# 🏭 Exemplo Industrial: Inspeção de Qualidade de Diâmetro

diametro_medido = float(input("Digite a medida do diâmetro da peça (mm): "))
medida_padrao = 50.0

if diametro_medido == medida_padrao:
    print("🟢 PEÇA APROVADA: Medida dentro do especificado.")
else:
    print("🔴 PEÇA REJEITADA: Medida fora do padrão (Enviar para refugo).")