# --- Resolução Desafio 1: Cofrinho Digital ---
meta = float(input("Digite a meta de economia R$: "))
acumulado = 0.0

while acumulado < meta:
    deposito = float(input("Digite o valor do depósito R$: "))
    acumulado += deposito
    print(f"💰 Total acumulado até agora: R$ {acumulado:.2f}".replace(".", ","))

print("🎉 Parabéns! Sua meta foi atingida com sucesso!")