import os
import json
from ttkbootstrap import ttk
from tkinter import StringVar, IntVar, DISABLED, NORMAL
from tkinter import filedialog, messagebox
from segmentacao import ia_controller

def build(frame, manager, id_rede=None):
    caminho_imgs = StringVar()
    caminho_masks = StringVar()
    num_epocas = IntVar(value=20)
    rede_selecionada = StringVar()
    redes_disponiveis = {}
    config_rede = {}

    def listar_redes_salvas():
        projetos_dir = os.path.join("projects")
        if not os.path.exists(projetos_dir):
            return {}

        redes = {}
        for nome_pasta in os.listdir(projetos_dir):
            path = os.path.join(projetos_dir, nome_pasta, "config.json")
            if os.path.isfile(path):
                try:
                    with open(path, "r", encoding="utf-8") as f:
                        config = json.load(f)
                        redes[nome_pasta] = config
                except:
                    continue
        return redes

    def preencher_campos(config):
        nome_label.config(text=f"Nome: {config['nome']}")
        arquitetura_label.config(text=f"Arquitetura: {config['arquitetura']}")
        classes_label.config(text=f"Classes: {', '.join(config['nomes_classes'])}")
        epocas_label.config(text=f"Épocas já treinadas: {config['parametros']['epocas_treinadas']}")

    def ao_selecionar_rede(event=None):
        rede_id = rede_selecionada.get()
        if not rede_id:
            return
        nonlocal config_rede
        config_rede = redes_disponiveis.get(rede_id, {})
        preencher_campos(config_rede)

    def buscar_diretorio(var_destino):
        caminho = filedialog.askdirectory()
        if caminho:
            var_destino.set(caminho)

    def iniciar_treinamento():
        if not config_rede:
            messagebox.showerror("Erro", "Nenhuma rede selecionada.")
            return

        imgs = caminho_imgs.get()
        masks = caminho_masks.get()
        epocas = num_epocas.get()

        if not imgs or not masks or epocas <= 0:
            messagebox.showerror("Erro", "Preencha todos os campos antes de treinar.")
            return

        nome_rede = config_rede["nome"]
        pasta_rede = os.path.join("projects", nome_rede)

        try:
            ia_controller.treinar_modelo(
                config=config_rede,
                imgs_path=imgs,
                masks_path=masks,
                output_dir=pasta_rede,
            )

            # Atualiza config.json com novas épocas
            config_rede["parametros"]["epocas_treinadas"] += epocas
            with open(os.path.join(pasta_rede, "config.json"), "w", encoding="utf-8") as f:
                json.dump(config_rede, f, indent=4, ensure_ascii=False)

            messagebox.showinfo("Sucesso", f"Rede treinada por +{epocas} épocas com sucesso.")
        except Exception as e:
            messagebox.showerror("Erro durante o treinamento", str(e))

    # Carregando redes
    redes_disponiveis.update(listar_redes_salvas())

    if id_rede and id_rede in redes_disponiveis:
        rede_selecionada.set(id_rede)
        config_rede = redes_disponiveis[id_rede]

    # Layout
    ttk.Label(frame, text="Treinar Rede Existente", font=("Segoe UI", 16, "bold")).pack(pady=(30, 10))

    form = ttk.Frame(frame)
    form.pack(padx=20, pady=10, fill="both", expand=True)

    ttk.Label(form, text="Selecionar rede:").pack(anchor="w")
    redes_cb = ttk.Combobox(form, values=list(redes_disponiveis.keys()), textvariable=rede_selecionada, state="readonly")
    redes_cb.pack(fill="x", pady=(0, 10))
    redes_cb.bind("<<ComboboxSelected>>", ao_selecionar_rede)

    # Informações da rede
    nome_label = ttk.Label(form, text="Nome: -")
    nome_label.pack(anchor="w")

    arquitetura_label = ttk.Label(form, text="Arquitetura: -")
    arquitetura_label.pack(anchor="w")

    classes_label = ttk.Label(form, text="Classes: -")
    classes_label.pack(anchor="w")

    epocas_label = ttk.Label(form, text="Épocas já treinadas: -")
    epocas_label.pack(anchor="w", pady=(0, 10))

    if config_rede:
        preencher_campos(config_rede)

    # Caminho das imagens
    ttk.Label(form, text="Diretório de imagens:").pack(anchor="w")
    img_frame = ttk.Frame(form)
    img_frame.pack(fill="x")
    ttk.Entry(img_frame, textvariable=caminho_imgs, width=60).pack(side="left", fill="x", expand=True)
    ttk.Button(img_frame, text="Buscar", command=lambda: buscar_diretorio(caminho_imgs)).pack(side="right", padx=5)

    # Caminho das máscaras
    ttk.Label(form, text="Diretório das máscaras:").pack(anchor="w", pady=(10, 0))
    mask_frame = ttk.Frame(form)
    mask_frame.pack(fill="x")
    ttk.Entry(mask_frame, textvariable=caminho_masks, width=60).pack(side="left", fill="x", expand=True)
    ttk.Button(mask_frame, text="Buscar", command=lambda: buscar_diretorio(caminho_masks)).pack(side="right", padx=5)

    # Número de épocas
    ttk.Label(form, text="Número de épocas:").pack(anchor="w", pady=(10, 0))
    ttk.Entry(form, textvariable=num_epocas).pack(fill="x", pady=5)

    # Botões
    ttk.Button(form, text="Iniciar Treinamento", bootstyle="success", command=iniciar_treinamento).pack(pady=(20, 10))
    ttk.Button(form, text="⬅ Voltar", bootstyle="secondary", command=lambda: manager.showView("home")).pack()
