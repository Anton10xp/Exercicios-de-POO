import tkinter as tk

from tkinter import messagebox, ttk


class Janela(tk.Tk):
    def __int__(self):
        super().__init__()
        self.title("Conversao de Temperatura")
        self.geometry("320x220")

        self.peso = tk.Entry(self)
        self.peso.pack(padx=10, pady= 10)


if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()