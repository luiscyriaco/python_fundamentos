saldo_conta = float(input("Digite o saldo disponível na sua conta (R$): "))
valor_compra = float(input("Digite o valor total da compra (R$): "))

# 1º Nível de Checagem: O saldo é suficiente?
if saldo_conta >= valor_compra:
    print("🟢 Pagamento Aprovado!")
    
    # 2º Nível de Checagem: Ganha frete grátis para compras a partir de R$ 100,00?
    if valor_compra >= 100.0:
        print("🚚 Parabéns! Sua compra atingiu R$ 100,00 e ganhou FRETE GRÁTIS!")
    else:
        print("📦 Compra aprovada. Taxa de frete padrão: R$ 15,00.")
        
else:
    diferenca = valor_compra - saldo_conta
    diferenca_br = f"{diferenca:.2f}".replace(".", ",")
    print(f"🔴 Transação Recusada: Saldo insuficiente. Faltam R$ {diferenca_br}.")