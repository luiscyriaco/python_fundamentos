import tkinter as tk

# 1. Cria a janela principal
janela = tk.Tk()
janela.title("Meu Primeiro Programa Gráfico")
janela.geometry("400x200")  # Largura x Altura em pixels

# 2. Adiciona um texto (Label)
rotulo = tk.Label(janela, text="Olá! Esta é uma janela gráfica.", font=("Arial", 12))
rotulo.pack(pady=20)  # Exibe o elemento com espaçamento vertical

# 3. Mantém a janela aberta aguardando interações
janela.mainloop()