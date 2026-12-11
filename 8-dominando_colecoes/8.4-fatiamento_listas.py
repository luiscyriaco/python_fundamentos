dias = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]

dias_uteis = dias[0:5]    # Pega dos índices 0 a 4 (Seg a Sex)
fim_de_semana = dias[5:]  # Do índice 5 até o final (Sab e Dom)
primeiros_tres = dias[:3] # Do início até o índice 2 (Seg a Qua)

print("Dias úteis:", dias_uteis)
print("Fim de semana:", fim_de_semana)