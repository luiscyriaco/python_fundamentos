pressao_bar = float(input("Digite a pressão do sistema hidráulico (bar): "))

if pressao_bar < 10.0:
    print("🔵 STATUS: Pressão Baixa (Aguardando carga do compressor)")
elif pressao_bar <= 25.0:
    print("🟢 STATUS: Pressão Normal (Sistema operando perfeitamente)")
elif pressao_bar <= 35.0:
    print("🟡 STATUS: Alerta de Sobrepressão (Atenção ao operador)")
else:
    print("🔴 STATUS: PARADA DE EMERGÊNCIA! Pressão em nível crítico!")