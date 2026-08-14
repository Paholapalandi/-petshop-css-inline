# ==========================================
# FUNERÁRIA SANTA LUZIA ⚫
# "Sua morte, nossa alegria."
# ==========================================

import tkinter as tk
from tkinter import ttk, messagebox

# ------------------------------------------
# PREÇOS
# ------------------------------------------

caixoes = {
    "Simples": 1200,
    "Luxo": 3500,
    "Madeira Nobre": 5200,
    "Branco Cerimonial": 4800,
    "Dourado Premium": 9000
}

flores = {
    "Sem flores": 0,
    "Rosas Brancas": 250,
    "Lírios": 320,
    "Coroa Simples": 450,
    "Coroa Premium": 950
}

velorio = {
    "4 horas": 400,
    "8 horas": 700,
    "12 horas": 1000,
    "24 horas": 1800
}

missa = {
    "Não": 0,
    "Sim": 350
}

transporte = {
    "Cidade": 500,
    "Outra cidade": 1500,
    "Outro estado": 4500
}

# ------------------------------------------
# FUNÇÃO CALCULAR
# ------------------------------------------

def calcular_total():

    total = 0

    total += caixoes[combo_caixao.get()]
    total += flores[combo_flores.get()]
    total += velorio[combo_velorio.get()]
    total += missa[combo_missa.get()]
    total += transporte[combo_transporte.get()]

    if check_jazigo.get() == 1:
        total += 2500

    total_label.config(
        text=f"TOTAL: R$ {total:,.2f}"
    )

    return total

# ------------------------------------------
# FUNÇÃO FINALIZAR
# ------------------------------------------

def finalizar():

    nome = entrada_nome.get()
    falecido = entrada_falecido.get()
    data = entrada_data.get()

    if nome == "" or falecido == "" or data == "":
        messagebox.showwarning(
            "Erro",
            "Preencha os campos obrigatórios."
        )
        return

    total = calcular_total()

    resumo = f"""
=========== RECIBO ===========

Família:
{nome}

Falecido:
{falecido}

Data do Enterro:
{data}

Caixão:
{combo_caixao.get()}

Flores:
{combo_flores.get()}

Velório:
{combo_velorio.get()}

Transporte:
{combo_transporte.get()}

Missa de 7º Dia:
{combo_missa.get()}

Nome no Jazigo:
{entrada_jazigo.get()}

TOTAL:
R$ {total:,.2f}

================================
Funerária Santa Luzia
"Sua morte, nossa alegria."
"""

    messagebox.showinfo(
        "Serviço Registrado",
        resumo
    )

# ------------------------------------------
# JANELA
# ------------------------------------------

janela = tk.Tk()
janela.title("Funerária Santa Luzia")
janela.geometry("850x900")
janela.config(bg="#111111")

# ------------------------------------------
# TÍTULO
# ------------------------------------------

titulo = tk.Label(
    janela,
    text="⚫ FUNERÁRIA SANTA LUZIA ⚫\nSua morte, nossa alegria.",
    font=("Arial", 24, "bold"),
    bg="#111111",
    fg="white"
)

titulo.pack(pady=20)

# ------------------------------------------
# FRAME PRINCIPAL
# ------------------------------------------

frame = tk.Frame(
    janela,
    bg="#222222",
    padx=25,
    pady=25
)

frame.pack(padx=20, pady=10, fill="both", expand=True)

# ------------------------------------------
# FUNÇÃO LABEL
# ------------------------------------------

def criar_label(texto):

    tk.Label(
        frame,
        text=texto,
        bg="#222222",
        fg="white",
        font=("Arial", 12, "bold")
    ).pack(anchor="w", pady=(10, 0))

# ------------------------------------------
# DADOS DA FAMÍLIA
# ------------------------------------------

criar_label("Nome da Família:")

entrada_nome = tk.Entry(
    frame,
    width=50,
    font=("Arial", 12)
)

entrada_nome.pack()

# ------------------------------------------
# FALECIDO
# ------------------------------------------

criar_label("Nome do Falecido:")

entrada_falecido = tk.Entry(
    frame,
    width=50,
    font=("Arial", 12)
)

entrada_falecido.pack()

# ------------------------------------------
# DATA
# ------------------------------------------

criar_label("Data do Enterro:")

entrada_data = tk.Entry(
    frame,
    width=50,
    font=("Arial", 12)
)

entrada_data.pack()

# ------------------------------------------
# CAIXÃO
# ------------------------------------------

criar_label("Modelo do Caixão:")

combo_caixao = ttk.Combobox(
    frame,
    values=list(caixoes.keys()),
    width=47
)

combo_caixao.pack()
combo_caixao.current(0)

# ------------------------------------------
# FLORES
# ------------------------------------------

criar_label("Flores:")

combo_flores = ttk.Combobox(
    frame,
    values=list(flores.keys()),
    width=47
)

combo_flores.pack()
combo_flores.current(0)

# ------------------------------------------
# VELÓRIO
# ------------------------------------------

criar_label("Tempo de Velório:")

combo_velorio = ttk.Combobox(
    frame,
    values=list(velorio.keys()),
    width=47
)

combo_velorio.pack()
combo_velorio.current(0)

# ------------------------------------------
# TRANSPORTE
# ------------------------------------------

criar_label("Tipo de Transporte:")

combo_transporte = ttk.Combobox(
    frame,
    values=list(transporte.keys()),
    width=47
)

combo_transporte.pack()
combo_transporte.current(0)

# ------------------------------------------
# MISSA
# ------------------------------------------

criar_label("Missa de 7º Dia:")

combo_missa = ttk.Combobox(
    frame,
    values=list(missa.keys()),
    width=47
)

combo_missa.pack()
combo_missa.current(0)

# ------------------------------------------
# JAZIGO
# ------------------------------------------

check_jazigo = tk.IntVar()

jazigo_box = tk.Checkbutton(
    frame,
    text="Adicionar Jazigo (+R$ 2.500)",
    variable=check_jazigo,
    bg="#222222",
    fg="white",
    selectcolor="#333333",
    font=("Arial", 11)
)

jazigo_box.pack(anchor="w", pady=10)

criar_label("Nome no Jazigo:")

entrada_jazigo = tk.Entry(
    frame,
    width=50,
    font=("Arial", 12)
)

entrada_jazigo.pack()

# ------------------------------------------
# OBSERVAÇÕES
# ------------------------------------------

criar_label("Observações:")

obs = tk.Text(
    frame,
    width=60,
    height=6,
    font=("Arial", 11)
)

obs.pack(pady=5)

# ------------------------------------------
# BOTÕES
# ------------------------------------------

frame_botoes = tk.Frame(
    janela,
    bg="#111111"
)

frame_botoes.pack(pady=20)

btn_calcular = tk.Button(
    frame_botoes,
    text="Calcular Total",
    font=("Arial", 14, "bold"),
    bg="#444444",
    fg="white",
    padx=15,
    pady=8,
    command=calcular_total
)

btn_calcular.grid(row=0, column=0, padx=10)

btn_finalizar = tk.Button(
    frame_botoes,
    text="Finalizar Serviço",
    font=("Arial", 14, "bold"),
    bg="#666666",
    fg="white",
    padx=15,
    pady=8,
    command=finalizar
)

btn_finalizar.grid(row=0, column=1, padx=10)

# ------------------------------------------
# TOTAL
# ------------------------------------------

total_label = tk.Label(
    janela,
    text="TOTAL: R$ 0,00",
    font=("Arial", 24, "bold"),
    bg="#111111",
    fg="#00ff99"
)

total_label.pack(pady=15)

# ------------------------------------------
# LOOP
# ------------------------------------------

janela.mainloop()