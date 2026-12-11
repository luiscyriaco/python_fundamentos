idade = int(input("Digite a sua idade: "))

if idade < 18:
    print("🎟️ Meia-entrada concedida por idade (Menor de 18 anos). Valor: R$ 15,00.")
else:
    estudante = input("Você possui carteirinha de estudante? (sim/nao): ").strip().lower()
    
    if estudante == "sim":
        print("🎟️ Meia-entrada concedida com carteirinha! Valor: R$ 15,00.")
    else:
        print("🎟️ Entrada inteira. Valor: R$ 30,00.")