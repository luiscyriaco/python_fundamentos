print("🔑 --- TENTATIVA DE LOGIN (Máx. 3 tentativas) ---")
tentativas = 0

while True:
    senha = input("Digite a senha: ")
    tentativas += 1
    
    if senha == "python123":
        print("🟢 Acesso liberado!")
        break  # Sai do laço imediatamente porque a senha está certa
        
    if tentativas == 3:
        print("🔴 Conta bloqueada por excesso de tentativas!")
        break  # Sai do laço porque esgotou as tentativas
        
    print(f"⚠️ Senha incorreta! Tentativas restantes: {3 - tentativas}")