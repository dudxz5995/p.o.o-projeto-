import tkinter as tk
from tkinter import messagebox


def tela_livros():

    for widget in janela.winfo_children():
        widget.destroy()

    janela.configure(bg="#eef3f8")

    tk.Label(
        janela,
        text="Biblioteca",
        font=("Arial", 28, "bold"),
        bg="#eef3f8"
    ).pack(pady=30)

    tk.Label(
        janela,
        text="Livros disponíveis:",
        font=("Arial", 14),
        bg="#eef3f8"
    ).pack(pady=10)

    lista = tk.Listbox(
        janela,
        width=50,
        height=12,
        font=("Arial", 13)
    )
    lista.pack(pady=20)

    livros = [
        "Dom Casmurro",
        "O Pequeno Príncipe",
        "Harry Potter e a Pedra Filosofal",
        "1984",
        "A Revolução dos Bichos",
        "O Hobbit",
        "Percy Jackson",
        "Senhor dos Anéis"
    ]

    for livro in livros:
        lista.insert(tk.END, livro)

    tk.Button(
        janela,
        text="Voltar ao Menu",
        width=20,
        height=2,
        bg="#20364b",
        fg="white",
        command=lambda: abrir_menu("Visitante")
    ).pack(pady=20)


def abrir_menu(nome):

    for widget in janela.winfo_children():
        widget.destroy()

    janela.configure(bg="#f5f5f5")

    tk.Label(
        janela,
        text=f"Bem-vindo, {nome}!",
        font=("Arial", 26, "bold"),
        bg="#f5f5f5"
    ).pack(pady=50)

    tk.Label(
        janela,
        text="Seja bem-vindo à Biblioteca.",
        font=("Arial", 14),
        bg="#f5f5f5"
    ).pack(pady=10)

    tk.Button(
        janela,
        text="Livros",
        width=20,
        height=2,
        bg="#1d6f42",
        fg="white",
        command=tela_livros
    ).pack(pady=15)

    tk.Button(
        janela,
        text="Sair",
        width=20,
        height=2,
        bg="#20364b",
        fg="white",
        command=tela_inicial
    ).pack(pady=15)


def tela_cadastro():

    for widget in janela.winfo_children():
        widget.destroy()

    janela.configure(bg="#dbe7f2")

    quadro = tk.Frame(
        janela,
        bg="white",
        bd=2,
        relief="ridge"
    )
    quadro.place(relx=0.5, rely=0.5, anchor="center", width=400, height=420)

    tk.Label(
        quadro,
        text="Cadastro",
        font=("Arial", 22, "bold"),
        bg="white"
    ).pack(pady=20)

    tk.Label(quadro, text="Nome", bg="white").pack()
    nome = tk.Entry(quadro, width=30)
    nome.pack(pady=5)

    tk.Label(quadro, text="Senha", bg="white").pack()
    senha = tk.Entry(quadro, show="*", width=30)
    senha.pack(pady=5)

    tk.Label(quadro, text="Confirmar senha", bg="white").pack()
    confirmar = tk.Entry(quadro, show="*", width=30)
    confirmar.pack(pady=5)

    def cadastrar():

        usuario = nome.get().strip()
        s1 = senha.get()
        s2 = confirmar.get()

        if usuario == "" or s1 == "" or s2 == "":
            messagebox.showerror("Erro", "Preencha todos os campos.")
            return

        if s1 != s2:
            messagebox.showerror("Erro", "As senhas são diferentes.")
            return

        messagebox.showinfo("Sucesso", "Cadastro realizado!")

        abrir_menu(usuario)

    tk.Button(
        quadro,
        text="Cadastrar",
        bg="#20364b",
        fg="white",
        width=20,
        height=2,
        command=cadastrar
    ).pack(pady=20)

    tk.Button(
        quadro,
        text="Voltar",
        command=tela_inicial
    ).pack()


def entrar():
    abrir_menu("Visitante")


def tela_inicial():

    for widget in janela.winfo_children():
        widget.destroy()

    janela.configure(bg="#f7f4ea")

    tk.Label(
        janela,
        text="Biblioteca Digital",
        font=("Arial", 30, "bold"),
        bg="#f7f4ea",
        fg="#1f5f73"
    ).pack(pady=80)

    tk.Label(
        janela,
        text="Organize e consulte seus livros de forma simples.",
        font=("Arial", 14),
        bg="#f7f4ea"
    ).pack(pady=10)

    tk.Button(
        janela,
        text="Cadastrar",
        width=20,
        height=2,
        bg="#d88700",
        fg="white",
        command=tela_cadastro
    ).pack(pady=15)

    tk.Button(
        janela,
        text="Entrar",
        width=20,
        height=2,
        bg="#20364b",
        fg="white",
        command=entrar
    ).pack()


janela = tk.Tk()
janela.title("Biblioteca")
janela.geometry("1024x800")
janela.resizable(False, False)

tela_inicial()

janela.mainloop()