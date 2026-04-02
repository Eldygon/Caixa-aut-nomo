import tkinter as tk
from tkinter import messagebox

# Banco de dados de produtos
banco_dados = {
     "01": ("Arroz", 5.00),
        "02": ("Feijão", 7.50),
        "03": ("Macarrão", 3.20),
        "04": ("Açúcar", 4.00),
        "05": ("Sal", 1.00),
        "06": ("Óleo de Soja", 8.50),
        "07": ("Farinha de Trigo", 4.80),
        "08": ("Café", 10.00),
        "09": ("Leite", 3.50),
        "10": ("Manteiga", 6.00),
        "11": ("Achocolatado", 6.30),
        "12": ("Bolacha", 2.50),
        "13": ("Maionese", 3.90),
        "14": ("Molho de Tomate", 2.70),
        "15": ("Refrigerante", 6.00),
        "16": ("Suco de Laranja", 4.00),
        "17": ("Detergente", 1.50),
        "18": ("Sabonete", 1.20),
        "19": ("Papel Higiênico", 3.00),
        "20": ("Escova de Dentes", 2.00),
        "21": ("Creme Dental", 3.00),
        "22": ("Shampoo", 7.80),
        "23": ("Condicionador", 8.00),
        "24": ("Amaciante", 5.50),
        "25": ("Desodorante", 6.50),
        "26": ("Água Sanitária", 3.30),
        "27": ("Sabão em Pó", 12.00),
        "28": ("Esponja de Aço", 1.00),
        "29": ("Arroz Integral", 6.00),
        "30": ("Feijão Preto", 8.00),
        "31": ("Vinagre", 2.50),
        "32": ("Fermento", 1.70),
        "33": ("Queijo Ralado", 3.20),
        "34": ("Batata Palha", 4.50),
        "35": ("Gelatina", 1.00),
        "36": ("Massa de Lasanha", 5.00),
        "37": ("Biscoito de Polvilho", 2.00),
        "38": ("Chocolate em Barra", 5.50),
        "39": ("Cereal", 4.80),
        "40": ("Granola", 6.00),
        "41": ("Ervilha", 3.00),
        "42": ("Milho", 3.10),
        "43": ("Lentilha", 4.00),
        "44": ("Erva-Mate", 8.00),
        "45": ("Creme de Leite", 2.50),
        "46": ("Leite Condensado", 3.80),
        "47": ("Iogurte", 2.00),
        "48": ("Requeijão", 5.30),
        "49": ("batata", 2.20),
        "50": ("Cenoura", 1.90)
    # Continue com os demais produtos conforme o exemplo
}

# Lista de compras
lista_compras = []

# Função para verificar o CPF
def cpf_na_nota():
    if var_cpf.get() == 's':
        cpf = entry_cpf.get()
        if len(cpf) != 11:
            messagebox.showerror("Erro", "CPF deve ter 11 dígitos.")
            return None
        return cpf
    return None

# Função para adicionar produto à lista de compras
def adicionar_produto():
    codigo = entry_codigo.get().strip()
    quantidade = int(entry_quantidade.get())
    produto = banco_dados.get(codigo)

    if produto:
        nome, preco = produto
        lista_compras.append((nome, preco, quantidade))
        listbox_compras.insert(tk.END, f"{nome} - {quantidade} Unid. x R${preco:.2f}")
        entry_codigo.delete(0, tk.END)
        entry_quantidade.delete(0, tk.END)
        entry_quantidade.insert(0, "1")
    else:
        messagebox.showerror("Erro", "Produto não encontrado no banco de dados.")

# Função para calcular o total
def calcular_total():
    total = sum(preco * quantidade for _, preco, quantidade in lista_compras)
    label_total.config(text=f"Total: R${total:.2f}")
    return total

# Função para finalizar a compra
def finalizar_compra():
    cpf = cpf_na_nota()
    total = calcular_total()
    pagamento = float(entry_pagamento.get())
    troco = pagamento - total

    if troco < 0:
        messagebox.showerror("Erro", "Pagamento insuficiente.")
    else:
        messagebox.showinfo("Troco", f"Troco: R${troco:.2f}")
        imprimir_nota(total, cpf)

# Função para imprimir a nota
def imprimir_nota(total, cpf=None):
    nota = "\n--- CUPOM FISCAL ELETRÔNICO ---\n"
    for nome, preco, quantidade in lista_compras:
        nota += f"{nome} - {quantidade} Unid. x R${preco:.2f} = R${preco * quantidade:.2f}\n"
    nota += f"Total: R${total:.2f}\n"
    if cpf:
        nota += f"CPF na nota: {cpf}\n"
    nota += "Obrigado pela compra!"

    messagebox.showinfo("Nota Fiscal", nota)

# Criando a interface
root = tk.Tk()
root.title("Sistema de Compras")

# CPF na Nota
label_cpf = tk.Label(root, text="CPF na Nota (s/n):")
label_cpf.grid(row=0, column=0, sticky="e")
var_cpf = tk.StringVar(value='n')
label_número_cpf = tk.Label(root, text="Digite o CPF:")
label_número_cpf.grid(row=1, column=0, stick="e")
entry_cpf_opcao = tk.Entry(root, textvariable=var_cpf, width=5)
entry_cpf_opcao.grid(row=0, column=1, sticky="w")
entry_cpf = tk.Entry(root, width=15)
entry_cpf.grid(row=1, column=1)

# Código do Produto
label_codigo = tk.Label(root, text="Código do Produto:")
label_codigo.grid(row=2, column=0, sticky="e")
entry_codigo = tk.Entry(root, width=15)
entry_codigo.grid(row=2, column=1, columnspan=2, sticky="w")

# Quantidade
label_quantidade = tk.Label(root, text="Quantidade:")
label_quantidade.grid(row=3, column=0, sticky="e")
entry_quantidade = tk.Entry(root, width=5)
entry_quantidade.insert(0, "1")
entry_quantidade.grid(row=3, column=1, sticky="w")

# Botão Adicionar Produto
btn_adicionar = tk.Button(root, text="Adicionar Produto", command=adicionar_produto)
btn_adicionar.grid(row=3, column=2)

# Lista de Compras
label_lista = tk.Label(root, text="Lista de Compras:")
label_lista.grid(row=4, column=0, columnspan=3)
listbox_compras = tk.Listbox(root, width=50)
listbox_compras.grid(row=5, column=0, columnspan=3)

# Total
label_total = tk.Label(root, text="Total: R$0.00")
label_total.grid(row=6, column=0, columnspan=3)

# Campo de Pagamento
label_pagamento = tk.Label(root, text="Pagamento:")
label_pagamento.grid(row=7, column=0, sticky="e")
entry_pagamento = tk.Entry(root, width=10)
entry_pagamento.grid(row=7, column=1)

# Botão Finalizar Compra
btn_finalizar = tk.Button(root, text="Finalizar Compra", command=finalizar_compra)
btn_finalizar.grid(row=6, column=2)

# Realizar pagamento 
btn_pagamento = tk.Button(root, text="Realizar pagamento", command=finalizar_compra)
btn_pagamento.grid(row=7, column=2)


root.mainloop()
