# --- Exemplo 1: Corrigindo uma palavra em uma frase ---
mensagem = "O curso de Java no SENAI é excelente!"
mensagem_corrigida = mensagem.replace("Java", "Python")

print("Original: ", mensagem)
print("Corrigida:", mensagem_corrigida)


# --- Exemplo 2: Padronizando um formato de data ---
data_br = "15/09/2026"
data_iso = data_br.replace("/", "-")

print("Data com traço:", data_iso)  # Saída: 15-09-2026


# --- Exemplo 3: Removendo espaços indesejados ---
codigo_bruto = "  SENAI  2026  "
codigo_limpo = codigo_bruto.replace(" ", "")

print("Código limpo:", codigo_limpo)  # Saída: SENAI202