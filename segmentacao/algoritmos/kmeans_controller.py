from ttkbootstrap import ttk
from tkinter import IntVar, messagebox
import cv2
import numpy as np
import os
from gui import window_controller

def build_configurador_kmeans(frame, imagens, saida):
    ttk.Label(frame, text="Segmentação por K-Means", font=("Segoe UI", 14, "bold")).pack(pady=10)

    k_var = IntVar(value=2)

    ttk.Label(frame, text="Número de Clusters (K):").pack(anchor="w", padx=10)
    ttk.Entry(frame, textvariable=k_var).pack(fill="x", padx=10, pady=5)

    def executar_kmeans():
        K = k_var.get()

        if not (2 <= K <= 20):
            messagebox.showerror("Erro", "Escolha um valor de K entre 2 e 20.")
            return

        if not os.path.exists(saida):
            os.makedirs(saida)

        for caminho_imagem in imagens:
            nome_arquivo = os.path.basename(caminho_imagem)
            img = cv2.imread(caminho_imagem)

            if img is None:
                print(f"Erro ao carregar imagem: {caminho_imagem}")
                continue

            Z = img.reshape((-1, 3))
            Z = np.float32(Z)

            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
            ret, label, center = cv2.kmeans(
                Z, K, None, criteria, 10, cv2.KMEANS_RANDOM_CENTERS
            )

            center = np.uint8(center)
            res = center[label.flatten()]
            resultado = res.reshape((img.shape))

            out_path = os.path.join(saida, f"kmeans_{nome_arquivo}")
            cv2.imwrite(out_path, resultado)

        messagebox.showinfo("Concluído", "Segmentação por K-Means finalizada com sucesso!")
        vManager = window_controller.Manager(frame)
        vManager.showView("home")
        

    ttk.Button(frame, text="Iniciar Segmentação", bootstyle="success", command=executar_kmeans).pack(pady=10)
