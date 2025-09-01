from ttkbootstrap import ttk
from tkinter import CENTER

def build(contentFrame : ttk.Frame, vManager):
    # Título principal
    titulo = ttk.Label(
        contentFrame,
        text="Sistema de Segmentação de Imagens com IA",
        font=("Segoe UI", 18, "bold"),
        anchor=CENTER,
        justify=CENTER
    )
    titulo.pack(pady=(40, 20))

    # Frame central com os botões
    botoes_frame = ttk.Frame(contentFrame)
    botoes_frame.pack(pady=10)

    # Botão: Segmentar Imagem
    btn_segmentar = ttk.Button(
        botoes_frame,
        text="📂 Segmentar Imagem",
        width=30,
        bootstyle="primary",
        command=lambda: vManager.showView("segmentation")
    )
    btn_segmentar.pack(pady=10)

    # Botão: Treinar Nova Rede
    btn_treinar = ttk.Button(
        botoes_frame,
        text="🧠 Criar Nova Rede",
        width=30,
        bootstyle="success",
        command=lambda: vManager.showView("training")
    )
    btn_treinar.pack(pady=10)
    
    # Botão: Carregar Projeto Salvo
    ttk.Button(
        botoes_frame,
        text="📂 Carregar Projeto Salvo",
        width=30,
        bootstyle="warning",
        command=lambda: vManager.showView("load_project")
    ).pack(pady=10)

    # Botão: Listar redes
    btn_treinar = ttk.Button(
        botoes_frame,
        text="🧠 Listar Redes",
        width=30,
        bootstyle="success",
        command=lambda: vManager.showView("networks_list")
    )
    btn_treinar.pack(pady=10)

    # Botão: Sobre o Sistema
    btn_sobre = ttk.Button(
        botoes_frame,
        text="ℹ️ Sobre o Sistema",
        width=30,
        bootstyle="info",
        command=lambda: vManager.showView("about")
    )
    btn_sobre.pack(pady=10)

    # Versão no rodapé
    versao = ttk.Label(
        contentFrame,
        text="v1.0 Beta",
        font=("Segoe UI", 8),
        foreground="gray"
    )
    versao.pack(side="bottom", pady=10)
