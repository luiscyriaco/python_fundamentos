# --- Resolução Desafio 2: Relatório de Estoque ---
estoque = {"Camisetas": 15, "Calças": 4, "Tênis": 8, "Meias": 2, "Bonés": 20}

print("📦 --- RELATÓRIO DE ESTOQUE ---")
for produto, quantidade in estoque.items():
    if quantidade >= 5:
        print(f"🟢 {produto}: {quantidade} unidades (Estoque OK)")
    else:
        print(f"🔴 {produto}: {quantidade} unidades (REPOSIÇÃO URGENTE!)")