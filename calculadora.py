import tkinter as tk

def clicar(botao):
    entrada.insert(tk.END, botao)

def calcular():
    try:
        resultado = eval(entrada.get())
        entrada.delete(0, tk.END)
        entrada.insert(0, str(resultado))
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Erro")

def limpar():
    entrada.delete(0, tk.END)

janela = tk.Tk()
janela.title("Calculadora")

entrada = tk.Entry(janela, width=20, font=("Arial", 16))
entrada.grid(row=0, column=0, columnspan=4)

botoes = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+"
]

linha = 1
coluna = 0

for botao in botoes:
    if botao == "=":
        tk.Button(janela, text=botao, width=5, height=2, command=calcular).grid(row=linha, column=coluna)
    else:
        tk.Button(janela, text=botao, width=5, height=2, command=lambda b=botao: clicar(b)).grid(row=linha, column=coluna)
    
    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1

tk.Button(janela, text="C", width=5, height=2, command=limpar).grid(row=linha, column=0)

janela.mainloop()
