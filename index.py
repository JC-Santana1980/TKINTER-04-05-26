from tkinter import *
from tkinter import ttk
from tkinter import messagebox

#janela principal
janela = Tk()
janela.title("Cadastro de Cliente")
janela.geometry("700x400")

#### Notebook (abas)
abas = ttk.Notebook(janela)
abas.pack(fill="both",expand=True)

#aba1 - Cadastro
aba1 = Frame(abas)
abas.add(aba1, text="Cadastro")

#aba2 - Tabela
aba2 = Frame(abas)
abas.add(aba2, text="Clientes Cadastrados")

#Funcao Cadastrar
def cadastrar():
    nome = entry_nome.get()
    telefone = entry_telefone.get()
    email = entry_email.get()
    cidade = entry_cidade.get()

    if nome == "" or telefone == "" or email =="" or cidade =="":
        messagebox.showwarning("Erro","Todos os campos sao obrigatorios! ")
    else:
        tabela.insert("",END,values=(nome, telefone, email, cidade))
        entry_nome.delete(0,END)
        entry_telefone.delete(0,END)
        entry_email.delete(0,END)
        entry_cidade.delete(0,END)  

        messagebox.showinfo("sucesso","Cliente cadastrado com sucesso")  


###aba Cadastro
Label(aba1, text="Nome").pack(pady=5)
entry_nome = Entry(aba1, width=40)
entry_nome.pack()

Label(aba1, text="Telefone").pack(pady=2)
entry_telefone = Entry(aba1, width=13)
entry_telefone.pack()

Label(aba1, text="Email").pack(pady=1)
entry_email = Entry(aba1, width=40)
entry_email.pack()

Label(aba1, text="Cidade/Estado").pack(pady=1)
entry_cidade = Entry(aba1, width=11)
entry_cidade.pack()

Button(
    aba1,
    text="Cadastrar",
    bg="green",
    fg="white",
    width=20,
    command=cadastrar
).pack(pady=20)


####aba tabela
colunas = ("Nome", "Telefone", "Email","Cidade")
tabela=ttk.Treeview(
    aba2,
    columns=colunas,
    show= "headings"
)

for col in colunas:
    tabela.heading(col, text=col)
    tabela.column(col, width=150)

tabela.pack(fill = "both", expand=True, pady=20)

janela.mainloop()

