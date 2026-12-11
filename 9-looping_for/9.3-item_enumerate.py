pódio = ["Ana", "Bruno", "Carla"]

# O argumento start=1 faz a contagem começar no 1 em vez de 0
# O enumerate traz no resultado(número, elemento)
for posição, atleta in enumerate(pódio, start=1):
    print(f"{posição}º Lugar: {atleta}")