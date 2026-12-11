fila = ["Ana", "Bruno", "Carla", "Daniel"]

fila.remove("Bruno")       # Remove o nome "Bruno"
atendido = fila.pop(0)     # Remove quem está na primeira posição ("Ana")

print(f"Cliente atendido: {atendido}")
print("Fila restante:", fila) # Saída: ['Carla', 'Daniel']

fila.clear()               # Esvazia a lista por completo
print("Fila final:", fila)    # Saída: []