total_sensores = 143
capacidade_caixa = 12

# Quantas caixas completas podemos encher?
caixas_fechadas = total_sensores // capacidade_caixa  # Saída: 11 caixas

# Quantos sensores vão sobrar avulsos?
sobra_sensores = total_sensores % capacidade_caixa    # Saída: 11 sensores

print(f"Preencher {caixas_fechadas} caixas e guardar {sobra_sensores} peças avulsas.")