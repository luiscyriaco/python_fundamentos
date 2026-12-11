log_sistema = "ERRO: Falha de comunicação no sensor 04"

# Verifica se a palavra "ERRO" está presente no log
tem_erro = "ERRO" in log_sistema
print(f"Falha detectada no log? {tem_erro}") # Saída: True

# Verifica se a palavra "CRÍTICO" NÃO está presente no log
sem_critico = "CRÍTICO" not in log_sistema
print(f"Sem nível crítico? {sem_critico}")  # Saída: True