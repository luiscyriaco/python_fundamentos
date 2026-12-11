usuario = input("Digite seu usuário: ").strip().lower()

if usuario == "aluno":
    senha = input("Digite sua senha: ")
    
    if senha == "1234":
        print("🟢 Login realizado com sucesso! Bem-vindo(a).")
    else:
        print("🔴 Senha incorreta. Tente novamente.")
else:
    print("🔴 Usuário não encontrado.")