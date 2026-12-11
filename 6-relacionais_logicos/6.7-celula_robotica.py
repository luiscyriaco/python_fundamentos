# --- Resolução: Validador de Célula Robótica ---

temp = float(input("Digite a temperatura da junta (°C): "))
gas = int(input("Digite o nível de gás (%): "))
operador_presente = input("Operador na zona de risco (sim/nao): ").strip().lower()

# Checagens individuais (Retornam True ou False)
temp_ok = temp <= 150.0
gas_ok = gas >= 20
operador_fora = operador_presente == "nao"

# Combinação lógica para liberação da máquina
celula_liberada = temp_ok and gas_ok and operador_fora

print("\n--- STATUS DE SEGURANÇA ---")
print(f"1. Temperatura OK (<= 150°C): {temp_ok}")
print(f"2. Nível de Gás OK (>= 20%):   {gas_ok}")
print(f"3. Zona de Risco Livre:        {operador_fora}")
print(f"\n🚀 CÉLULA LIBERADA PARA SOLDA: {celula_liberada}")