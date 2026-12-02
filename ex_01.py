import tkinter as tk

from tkinter import messagebox, ttk


class Janela(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculadora de IMC")
        self.geometry("320x220")

        self.texto_peso = tk.Label(text = "Digite o Peso: (Kg) abaixo:")
        self.texto_peso.pack(padx = 5)
        self.peso = tk.Entry(self)
        self.peso.pack(padx = 10, pady = 10)

        self.texto_altura = tk.Label(text = "Digite a sua altura abaixo: ")
        self.texto_altura.pack(padx = 15)

        self.altura = tk.Entry(self)
        self.altura.pack(padx = 20)

        self.botao_calculo = tk.Button(self, text = "Calcular o IMC", command = self.calculo_IMC)
        self.botao_calculo.pack(padx = 25)

        self.mostrar_imc = tk.Label(self, text = " ")
        self.mostrar_imc.pack(padx = 5)


    def calculo_IMC(self):
        try:
            peso = float (self.peso.get())
            altura = float(self.altura.get())
        
        except ValueError:
            self.mostrar_imc.config(text = "Dados Invalidos")
            return

        if peso <= 0 or altura <= 0:
            self.mostrar_imc.config(text="Dados invalidos")
            return
        
        imc = peso / altura ** 2


        if imc < 18.5:
            resultado = "Abaixo do peso"

        elif imc < 25:
            resultado = "Peso normal"

        elif imc < 29.9:
            resultado = "Sobre-peso"

        else:
            resultado = "Obesidade"

        self.mostrar_imc.config(text = f"IMC: {imc:.1f}, Classificação: {resultado}")

if __name__ == "__main__":
    janela = Janela()
    janela.mainloop()