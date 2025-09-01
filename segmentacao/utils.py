import os
import scipy.io
import numpy as np
from PIL import Image

EXTENSOES_VALIDAS = (".png", ".jpg", ".jpeg", ".bmp")

def obter_lista_imagens(caminho: str) -> list[str]:
    """
    Retorna uma lista de caminhos de imagens a partir de um único arquivo ou diretório.
    """
    if not os.path.exists(caminho):
        raise FileNotFoundError(f"Caminho não encontrado: {caminho}")
    
    if os.path.isfile(caminho) and caminho.lower().endswith(EXTENSOES_VALIDAS):
        return [caminho]

    elif os.path.isdir(caminho):
        arquivos = [
            os.path.join(caminho, nome)
            for nome in os.listdir(caminho)
            if nome.lower().endswith(EXTENSOES_VALIDAS)
        ]
        return arquivos

    else:
        raise ValueError("Caminho inválido. Esperado: imagem válida ou diretório com imagens.")

def converter_masks_mat_para_png(pasta_mat, pasta_saida):
    """
    Converte todos os arquivos .mat da pasta de máscaras para imagens .png em tons de cinza.
    A máscara usada será a primeira segmentação disponível no arquivo .mat.

    :param pasta_mat: Caminho para a pasta contendo os arquivos .mat.
    :param pasta_saida: Caminho para a pasta onde serão salvas as máscaras em .png.
    """
    os.makedirs(pasta_saida, exist_ok=True)

    arquivos = [f for f in os.listdir(pasta_mat) if f.lower().endswith('.mat')]

    if not arquivos:
        print("[Conversor] Nenhum arquivo .mat encontrado.")
        return

    print(f"[Conversor] Convertendo {len(arquivos)} arquivos .mat...")

    for arquivo in arquivos:
        try:
            nome_base = os.path.splitext(arquivo)[0]
            caminho_mat = os.path.join(pasta_mat, arquivo)
            mat = scipy.io.loadmat(caminho_mat)

            segmentacoes = mat["groundTruth"]
            mask = segmentacoes[0, 0][0][0][0]  # Acesso à máscara principal

            img_mask = Image.fromarray(mask.astype(np.uint8))
            caminho_saida = os.path.join(pasta_saida, f"{nome_base}.png")
            img_mask.save(caminho_saida)

        except Exception as e:
            print(f"[Conversor] Erro ao converter {arquivo}: {e}")

    print("[Conversor] Conversão finalizada.")