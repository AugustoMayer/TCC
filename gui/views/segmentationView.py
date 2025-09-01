import ttkbootstrap as ttk
from tkinter import filedialog, StringVar, CENTER, DISABLED, NORMAL
from segmentacao import segmentation_controller

def build(contentFrame : ttk.Frame, vManager):
    # Estados internos para validação dos campos
    caminho_entrada = StringVar()
    caminho_saida = StringVar()
    modelo_escolhido = StringVar()

    # 🔄 Função para validar os campos e ativar/desativar o botão
    def validar_campos():
        if caminho_entrada.get() and caminho_saida.get() and modelo_escolhido.get():
            btn_segmentar.config(state=NORMAL)
        else:
            btn_segmentar.config(state=DISABLED)

    # 🔍 Buscar imagem ou pasta
    def buscar_entrada():
        tipo = filedialog.askopenfilename(title="Selecionar imagem",
                                          filetypes=[("Imagens", "*.png *.jpg *.jpeg *.bmp")])
        if tipo:
            caminho_entrada.set(tipo)
            validar_campos()

    # 💾 Buscar pasta de saída
    def buscar_saida():
        destino = filedialog.askdirectory(title="Selecionar destino")
        if destino:
            caminho_saida.set(destino)
            validar_campos()

    # 🧠 Iniciar segmentação (placeholder por enquanto)
    def iniciar_segmentacao():
        entrada = caminho_entrada.get()
        saida = caminho_saida.get()
        metodo = modelo_escolhido.get()
        print(f"Entrada: {entrada} | Saida: {saida} | Metodo: {metodo}")
        segmentation_controller.executar_segmentacao(metodo, contentFrame, entrada, saida)

    # Título
    ttk.Label(contentFrame, text="Segmentação de Imagem", font=("Segoe UI", 16, "bold")).pack(pady=(30, 10))

    # Frame de entrada
    entrada_frame = ttk.Frame(contentFrame)
    entrada_frame.pack(pady=10, padx=20, fill="x")

    ttk.Label(entrada_frame, text="Imagem ou pasta de imagens:").pack(anchor="w")
    entrada_field = ttk.Entry(entrada_frame, textvariable=caminho_entrada, width=60)
    entrada_field.pack(side="left", padx=(0, 10))
    ttk.Button(entrada_frame, text="Buscar", bootstyle="primary", command=buscar_entrada).pack(side="left")

    # Frame de saída
    saida_frame = ttk.Frame(contentFrame)
    saida_frame.pack(pady=10, padx=20, fill="x")

    ttk.Label(saida_frame, text="Destino da segmentação:").pack(anchor="w")
    saida_field = ttk.Entry(saida_frame, textvariable=caminho_saida, width=60)
    saida_field.pack(side="left", padx=(0, 10))
    ttk.Button(saida_frame, text="Buscar", bootstyle="primary", command=buscar_saida).pack(side="left")

    # Seleção do modelo
    modelo_frame = ttk.Frame(contentFrame)
    modelo_frame.pack(pady=10, padx=20, fill="x")

    ttk.Label(modelo_frame, text="Selecionar modelo:").pack(anchor="w")
    modelos = ["K-means", "Otsu", "Histograma"]
    modelo_combo = ttk.Combobox(modelo_frame, values=modelos, textvariable=modelo_escolhido, state="readonly")
    modelo_combo.pack(fill="x")
    modelo_combo.bind("<<ComboboxSelected>>", lambda e: validar_campos())

    # Botão de segmentar
    btn_segmentar = ttk.Button(contentFrame, text="Iniciar Segmentação", bootstyle="success", state=DISABLED, command=iniciar_segmentacao)
    btn_segmentar.pack(pady=(20, 10))

    # Botão voltar
    ttk.Button(contentFrame, text="⬅ Voltar", bootstyle="secondary", command=lambda: vManager.showView("home")).pack()
