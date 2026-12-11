entrada_usuario = input("Digite a sua idade: ")

# Mesmo que o aluno digite 17, o retorno continuará sendo 'str'
print(f"Valor digitado: {entrada_usuario}")
print(f"Tipo real do dado capturado: {type(entrada_usuario)}")  # Saída: <class 'str'>