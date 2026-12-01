import tkinter as tk

from tkinter import messagebox, ttk


class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Conversao de Temperatura")
        self.geometry("320x220")

        self.texto_peso = tk.Label(text= "Digite o Peso: (Kg) abaixo:")
        self.texto_peso.pack(padx= 5)
        self.peso = tk.Entry(self)
        self.peso.pack(padx=10, pady= 10)


if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()