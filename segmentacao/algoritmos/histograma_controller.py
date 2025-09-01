from ttkbootstrap import ttk
from tkinter import IntVar, messagebox, Toplevel, Label
from PIL import Image, ImageTk
import os
import cv2
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

def build_configurador_histograma(frame, imagens, saida):
    ttk.Label(frame, text="Segmentação por Histograma", font=("Segoe UI", 14, "bold")).pack(pady=10)

    limiar_var = IntVar(value=128)

    ttk.Label(frame, text="Valor do limiar (0 a 255):").pack(anchor="w", padx=10)
    ttk.Entry(frame, textvariable=limiar_var).pack(fill="x", padx=10, pady=5)

    # Mostrar histograma da primeira imagem
    img0 = cv2.imread(imagens[0], cv2.IMREAD_GRAYSCALE)
    fig, ax = plt.subplots(figsize=(4, 2))
    ax.hist(img0.ravel(), bins=256, range=(0, 256), color='gray')
    ax.set_title("Histograma da imagem 1")
    ax.set_xlabel("Intensidade")
    ax.set_ylabel("Frequência")
    fig.tight_layout()

    canvas = FigureCanvasTkAgg(fig, master=frame)
    canvas.draw()
    canvas.get_tk_widget().pack(padx=10, pady=10)

    def visualizar_segmentacao():
        img = cv2.imread(imagens[0], cv2.IMREAD_GRAYSCALE)
        threshold = limiar_var.get()

        _, binarizada = cv2.threshold(img, threshold, 255, cv2.THRESH_BINARY)

        # Cria janela pop-up com imagem
        top = Toplevel()
        top.title("Pré-visualização")

        im = Image.fromarray(binarizada)
        im = im.resize((300, 300))
        tk_im = ImageTk.PhotoImage(im)

        label = Label(top, image=tk_im)
        label.image = tk_im
        label.pack(padx=10, pady=10)

    def salvar_segmentacoes():
        threshold = limiar_var.get()
        if not os.path.exists(saida):
            os.makedirs(saida)

        for caminho in imagens:
            nome = os.path.basename(caminho)
            img = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)
            _, binarizada = cv2.threshold(img, threshold, 255, cv2.THRESH_BINARY)
            out_path = os.path.join(saida, f"hist_{threshold}_{nome}")
            cv2.imwrite(out_path, binarizada)

        messagebox.showinfo("Sucesso", f"Segmentação salva com threshold = {threshold}.")

    # Botões de ação
    botoes = ttk.Frame(frame)
    botoes.pack(pady=10)

    ttk.Button(botoes, text="Visualizar Segmentação", bootstyle="info", command=visualizar_segmentacao).pack(side="left", padx=5)
    ttk.Button(botoes, text="Salvar Segmentações", bootstyle="success", command=salvar_segmentacoes).pack(side="left", padx=5)
