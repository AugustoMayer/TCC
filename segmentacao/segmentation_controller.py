from segmentacao.algoritmos import kmeans_controller, otsu_controller, histograma_controller
from segmentacao.utils import obter_lista_imagens


def executar_segmentacao(metodo, frame, entrada, saida):
    metodo = metodo.lower()
    mapeamento_segmentacao = {
        "k-means": kmeans_controller.build_configurador_kmeans,
        "otsu": otsu_controller.build_configurador_otsu,
        "histograma": histograma_controller.build_configurador_histograma,
    }
    if metodo in mapeamento_segmentacao:
        imagens = obter_lista_imagens(entrada)
        mapeamento_segmentacao[metodo](frame, imagens, saida)
    else:
        raise ValueError(f"Método de segmentação '{metodo}' não reconhecido.")