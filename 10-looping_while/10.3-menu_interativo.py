opcao = ""

while opcao != "0":
    print("\n📱 --- MENU DO APLICATIVO ---")
    print("1 - Ver Saldo")
    print("2 - Fazer Recarga")
    print("3 - Suporte ao Cliente")
    print("0 - Sair")
    
    opcao = input("Escolha uma opção: ").strip()
    
    if opcao == "1":
        print("💰 Seu saldo atual é R$ 45,00.")
    elif opcao == "2":
        print("📲 Recarga efetuada com sucesso!")
    elif opcao == "3":
        print("🎧 Conectando com o atendente...")
    elif opcao == "0":
        print("👋 Saindo do sistema. Até logo!")
    else:
        print("❌ Opção inválida. Tente novamente.")