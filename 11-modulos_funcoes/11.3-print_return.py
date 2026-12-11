# ❌ Função que apenas imprime (Não permite reutilizar o resultado):
def somar_com_print(a, b):
    print(a + b)

# ✅ Função com 'return' (Devolve o valor para o programa):
def calcular_media(nota1, nota2):
    media = (nota1 + nota2) / 2
    return media  # Envia o resultado de volta

# Guardando o retorno da função em uma variável:
minha_media = calcular_media(8.5, 7.5)
print(f"Média calculada: {minha_media:.1f}")

if minha_media >= 7.0:
    print("🟢 Aluno Aprovado!")