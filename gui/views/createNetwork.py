from ttkbootstrap import ttk
from tkinter import filedialog, StringVar, IntVar, DoubleVar, CENTER, DISABLED, NORMAL
from db import db_controller
from . import loadProjectView

def build(frame, manager):
    # Variáveis de estado
    nome_projeto = StringVar()
    num_classes = IntVar(value=2)
    taxa_aprendizado = DoubleVar(value=0.001)
    arquitetura = StringVar()
    campos_classes = []
    
    def criar_rede(treinar_agora=False):
        dados_rede = {
            "nome": nome_projeto.get(),
            "num_classes": num_classes.get(),
            "nomes_classes": [c.get() for c in campos_classes],
            "arquitetura": arquitetura.get(),
            "taxa_aprendizado": taxa_aprendizado.get()
        }

        id_rede = db_controller.salvar_nova_rede(dados_rede)
        print(f"Rede criada com ID: {id_rede}")

        if treinar_agora:
            loadProjectView.build(frame, manager, id_rede)

    def validar_campos(*args):
        try:
            # Verifica se a taxa de aprendizado é um número válido
            taxa_valida = float(taxa_aprendizado.get()) > 0
        except (ValueError, TypeError):
            taxa_valida = False
            
        nomes_classes_preenchidos = all([c.get().strip() for c in campos_classes])
        if (
            nome_projeto.get().strip() and
            num_classes.get() >= 2 and
            arquitetura.get() and
            nomes_classes_preenchidos and
            taxa_valida  # Adicionada esta verificação
        ):
            btn_treinar.config(state=NORMAL)
            btn_criar.config(state=NORMAL)
        else:
            btn_treinar.config(state=DISABLED)
            btn_criar.config(state=DISABLED)

    def atualizar_campos_classes(*args):
        for widget in classes_frame.winfo_children():
            widget.destroy()
        campos_classes.clear()

        for i in range(num_classes.get()):
            nome_sugerido = f"n{i+1}"
            var = StringVar(value=nome_sugerido)  # <-- Aqui colocamos o valor inicial
            var.trace_add("write", validar_campos)
            campos_classes.append(var)
            ttk.Label(classes_frame, text=f"Classe {i+1}:").pack(anchor="w")
            entry = ttk.Entry(classes_frame, textvariable=var)
            entry.pack(fill="x", pady=2)
        validar_campos()

    # Layout da tela
    ttk.Label(frame, text="Criar Nova Rede de Segmentação", font=("Segoe UI", 16, "bold")).pack(pady=(30, 10))

    form = ttk.Frame(frame)
    form.pack(padx=20, pady=10, fill="both", expand=True)
    
    # Nome do projeto
    ttk.Label(form, text="Nome do projeto:").pack(anchor="w")
    entry_nome = ttk.Entry(form, textvariable=nome_projeto)
    entry_nome.pack(fill="x", pady=5)
    nome_projeto.trace_add("write", validar_campos)

    # Número de classes
    ttk.Label(form, text="Número de classes (mínimo 2):").pack(anchor="w")
    spin = ttk.Spinbox(form, from_=2, to=50, textvariable=num_classes, command=atualizar_campos_classes, width=5)
    spin.pack(anchor="w", pady=5)
    num_classes.trace_add("write", validar_campos)

    # Nomes das classes
    classes_frame = ttk.Frame(form)
    classes_frame.pack(fill="x", pady=(5, 10))

    # Arquitetura
    ttk.Label(form, text="Arquitetura da rede:").pack(anchor="w", pady=(10, 0))
    arquitetura_cb = ttk.Combobox(form, values=["U-Net", "DeepLabV3+"], textvariable=arquitetura, state="readonly")
    arquitetura_cb.pack(fill="x")
    arquitetura.trace_add("write", validar_campos)

    # Taxa de aprendizado
    ttk.Label(form, text="Taxa de aprendizado:").pack(anchor="w", pady=(10, 0))
    entry_taxa = ttk.Entry(form, textvariable=taxa_aprendizado)
    entry_taxa.pack(fill="x", pady=2)
    taxa_aprendizado.trace_add("write", validar_campos)
    
    # Botões
    btn_criar = ttk.Button(form, text="Criar Rede", bootstyle="primary", state=DISABLED, command=lambda: criar_rede(False))
    btn_criar.pack(pady=(10, 5))

    btn_treinar = ttk.Button(form, text="Criar e Treinar Agora", bootstyle="success", state=DISABLED, command=lambda: criar_rede(True))
    btn_treinar.pack(pady=(0, 10))

    # Voltar
    ttk.Button(form, text="⬅ Voltar", bootstyle="secondary", command=lambda: manager.showView("home")).pack()
    
    # Inicialização
    atualizar_campos_classes()