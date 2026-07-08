import tkinter as tk
from telas.inicio import tela_inicio

janela = tk.Tk()
janela.title("Meu Sistema")
janela.geometry("1024x800")

tela_inicio(janela)

janela.mainloop()