import tkinter as tk
from tkinter import messagebox

# Funcao executada ao clicar no botao
def salvar_anotacao():
    texto_digitado = campo_texto.get().strip()
    
    if texto_digitado == "":
        messagebox.showwarning("Aviso", "Digite algum texto antes de salvar!")
    else:
        # Grava a anotacao no arquivo de texto
        with open("12-janelas_arquivos/12.4-anotacoes.txt", "a", encoding="utf-8") as arquivo:
            arquivo.write(texto_digitado + "\n")
            
        messagebox.showinfo("Sucesso", "Anotação salva no arquivo '12-janelas_arquivos/12.4-anotacoes.txt'!")
        campo_texto.delete(0, tk.END)  # Limpa o campo de texto

# --- Montagem da Interface Gráfica ---
janela = tk.Tk()
janela.title("Gerador de Anotações SENAI")
janela.geometry("400x250")

# Rótulo de instrução
lbl_instrucao = tk.Label(janela, text="Digite sua anotação abaixo:", font=("Arial", 11))
lbl_instrucao.pack(pady=10)

# Campo de Entrada (Input Gráfico)
campo_texto = tk.Entry(janela, width=40, font=("Arial", 11))
campo_texto.pack(pady=5)

# Botão de Ação
btn_salvar = tk.Button(janela, text="💾 Salvar no Arquivo", command=salvar_anotacao, bg="#4CAF50", fg="white", font=("Arial", 11, "bold"))
btn_salvar.pack(pady=20)

# Loop principal da janela
janela.mainloop()