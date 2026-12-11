# 🏭 Exemplo Industrial: Alerta de Temperatura do Motor

temperatura_motor = float(input("Digite a temperatura do motor (°C): "))

# Checagem simples
if temperatura_motor > 85.0:
    print("⚠️ ALERTA: Motor operando acima da temperatura limite!")
    print("⚠️ Ligue o sistema de refrigeração secundário.")

print("Monitoramento concluído.")