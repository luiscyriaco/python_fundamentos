# O parâmetro encoding="utf-8" garante que acentos e emojis funcionem corretamente
with open("12-janelas_arquivos/12.1-historico_vendas.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write("Camiseta - R$ 59.90\n")
    arquivo.write("Tênis - R$ 199.00\n")

print("🟢 Dados gravados com sucesso no arquivo '12-janelas_arquivos/12.1-historico_vendas.txt'!")