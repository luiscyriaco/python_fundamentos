# Obriga o usuário a responder apenas 'S' ou 'N'
resposta = input("Deseja ativar as notificações? (S/N): ").strip().upper()

# Enquanto a resposta NÃO for 'S' E NÃO for 'N', repete a pergunta
while resposta not in ("S", "N"):
    print("⚠️ Opção inválida! Digite apenas 'S' para Sim ou 'N' para Não.")
    resposta = input("Deseja ativar as notificações? (S/N): ").strip().upper()

print(f"🟢 Opção registrada: {resposta}")