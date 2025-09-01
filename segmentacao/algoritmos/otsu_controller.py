from ttkbootstrap import ttk
from tkinter import messagebox
import os
import cv2

def build_configurador_otsu(frame, imagens, saida):
    ttk.Label(frame, text="Segmentação por Otsu", font=("Segoe UI", 14, "bold")).pack(pady=10)

    ttk.Label(frame, text="Este método não requer configuração adicional.").pack(pady=5)

    def executar_otsu():
        if not os.path.exists(saida):
            os.makedirs(saida)

        for caminho in imagens:
            nome = os.path.basename(caminho)
            img = cv2.imread(caminho, cv2.IMREAD_GRAYSCALE)

            if img is None:
                print(f"Erro ao carregar imagem: {caminho}")
                continue

            _, binarizada = cv2.threshold(img, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

            out_path = os.path.join(saida, f"otsu_{nome}")
            cv2.imwrite(out_path, binarizada)

        messagebox.showinfo("Concluído", "Segmentação por Otsu finalizada com sucesso!")

    ttk.Button(frame, text="Executar Segmentação", bootstyle="success", command=executar_otsu).pack(pady=10)
