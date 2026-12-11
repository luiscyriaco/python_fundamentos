# --- EXEMPLO: LIBERAÇÃO DE MÁQUINA CNC ---

# Estado do botão físico no painel:
# False = Botão solto (Normal)
# True  = Botão afundado/pressionado (Emergência)
emergencia_pressionada = False

# A máquina só pode ligar se o botão NÃO estiver pressionado
maquina_liberada = not emergencia_pressionada

print(f"Emergência pressionada? {emergencia_pressionada}")
print(f"A máquina pode rodar?   {maquina_liberada}")