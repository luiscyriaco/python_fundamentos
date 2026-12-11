grade_fechada = True
emergencia_desativada = True

# Ambas precisam ser True
sistema_pronto = grade_fechada and emergencia_desativada
print(f"Sistema Liberado: {sistema_pronto}") # Saída: True