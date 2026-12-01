import tkinter as tk

from tkinter import messagebox, ttk


class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de IMC")
        self.geometry("320x220")

        self.texto_peso = tk.Label(text= "Digite o Peso: (Kg) abaixo:")
        self.texto_peso.pack(padx= 5)
        self.peso = tk.Entry(self)
        self.peso.pack(padx=10, pady= 10)

        self.texto_altura = tk.Label(text="Digite a sua altura abaixo: ")
        self.texto_altura.pack(padx= 15)

        self.altra = tk.Entry(self)
        self.altra.pack(padx= 20)
        

    def calculo_IMC(self):
        return self.peso / self.altura ** 2


if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()