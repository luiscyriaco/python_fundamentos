# 🔴 SEM PARÊNTESES (Erro comum de cálculo de média):
# Executa primeiro 20 / 2 = 10, e depois soma 10 + 10 = 20.0
media_errada = 10 + 20 / 2
print(f"Média Incorreta: {media_errada}")  # Saída: 20.0

# 🟢 COM PARÊNTESES (Forma correta):
# Executa primeiro (10 + 20) = 30, e depois divide por 2 = 15.0
media_correta = (10 + 20) / 2
print(f"Média Correta:   {media_correta}")  # Saída: 15.0