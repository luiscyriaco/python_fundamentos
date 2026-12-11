tem_ingresso = True
tem_documento = False


# ❌ COM OPERADOR 'and' (Mensagem genérica - o usuário não sabe qual foi o problema):
if tem_ingresso and tem_documento:
    print("Entrada liberada no show.")
else:
    print("Entrada negada.") 


# ✅ COM 'if' ANINHADO (Diagnóstico exato do problema):
if tem_ingresso:
    if tem_documento:
        print("🟢 Entrada liberada! Bom show!")
    else:
        print("⚠️ Apresente um documento com foto para entrar!")
else:
    print("⚠️ Você precisa comprar o ingresso primeiro!")