# --- Resolução Desafio 1: Controle de Estoque ---
estoque = ["Monitor", "Mouse", "Teclado", "Mouse", "Gabinete"]

qtd_mouse = estoque.count("Mouse")
print(f"O item 'Mouse' aparece {qtd_mouse} vez(es) no estoque.")

estoque.append("Headset")
estoque.remove("Mouse")

print("Estoque atualizado:", estoque)
print(f"Total de itens no estoque: {len(estoque)}")