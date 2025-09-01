from ttkbootstrap import ttk
from tkinter import BOTH, CENTER, messagebox
from db import db_controller
import os
import json

def build(frame, manager):
    ttk.Label(frame, text="Gerenciamento de Redes Criadas", font=("Segoe UI", 16, "bold")).pack(pady=(30, 10))

    tree = ttk.Treeview(frame, columns=("id", "nome", "arquitetura", "classes", "data"), show="headings")
    tree.heading("id", text="ID")
    tree.heading("nome", text="Nome")
    tree.heading("arquitetura", text="Arquitetura")
    tree.heading("classes", text="Nº de Classes")
    tree.heading("data", text="Criado em")

    tree.column("id", width=100, anchor=CENTER)
    tree.column("nome", width=160)
    tree.column("arquitetura", width=120)
    tree.column("classes", width=100, anchor=CENTER)
    tree.column("data", width=180, anchor=CENTER)

    tree.pack(padx=20, pady=10, fill=BOTH, expand=True)

    def carregar_redes():
        for i in tree.get_children():
            tree.delete(i)
        redes = db_controller.listar_redes()
        for r in redes:
            tree.insert("", "end", values=(r["id"], r["nome"], r["arquitetura"], r["num_classes"], r["data_criacao"]))

    def excluir_rede():
        item = tree.selection()
        if not item:
            messagebox.showwarning("Nenhuma seleção", "Selecione uma rede para excluir.")
            return
        valores = tree.item(item, "values")
        id_rede = valores[0]
        nome = valores[1]

        confirm = messagebox.askyesno("Confirmar exclusão", f"Deseja realmente excluir a rede '{nome}'?")
        if confirm:
            sucesso = db_controller.excluir_rede(nome)
            if sucesso:
                carregar_redes()
                messagebox.showinfo("Sucesso", f"Rede '{nome}' excluída com sucesso.")
            else:
                messagebox.showerror("Erro", f"Não foi possível excluir a rede '{nome}'.")

    # Botões
    botoes = ttk.Frame(frame)
    botoes.pack(pady=10)

    ttk.Button(botoes, text="Excluir Rede Selecionada", bootstyle="danger", command=excluir_rede).pack(side="left", padx=5)
    ttk.Button(botoes, text="⬅ Voltar", bootstyle="secondary", command=lambda: manager.showView("home")).pack(side="left", padx=5)

    carregar_redes()
