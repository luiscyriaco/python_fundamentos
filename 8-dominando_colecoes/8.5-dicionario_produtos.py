# Criando um dicionário de produto
produto = {
    "nome": "Teclado Mecânico",
    "preco": 250.00,
    "estoque": 15
}

# Acessando valores pela chave
print("Produto:", produto["nome"])
print("Preço R$:", produto["preco"])

# Adicionando ou alterando chaves
produto["estoque"] = 20         # Atualiza valor existente
produto["marca"] = "Logitech"    # Cria nova chave

print("Dicionário atualizado:", produto)