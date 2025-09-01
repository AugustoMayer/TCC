import os
import json
from datetime import datetime

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
BASE_DIR = os.path.join(ROOT_DIR, "projects")
GLOBAL_CONFIG_PATH = os.path.join(ROOT_DIR, "db", "global_configs.json")

def obter_proximo_id() -> str:
    # Se o arquivo não existir, cria com id 0
    if not os.path.exists(GLOBAL_CONFIG_PATH):
        with open(GLOBAL_CONFIG_PATH, "w") as f:
            json.dump({"next_id": 0}, f)

    with open(GLOBAL_CONFIG_PATH, "r") as f:
        dados = json.load(f)

    next_id = dados.get("next_id", 0)
    novo_id = next_id + 1

    # Atualiza o valor
    with open(GLOBAL_CONFIG_PATH, "w") as f:
        json.dump({"next_id": novo_id}, f)

    return f"rede_{novo_id:04d}"

def criar_pasta_base():
    if not os.path.exists(BASE_DIR):
        os.makedirs(BASE_DIR)

def salvar_nova_rede(dados: dict) -> str:

    id_rede = obter_proximo_id()
    pasta = os.path.join(BASE_DIR, dados["nome"])
    os.makedirs(pasta, exist_ok=True)

    dados_completos = {
        "id": id_rede,
        "nome": dados["nome"],
        "arquitetura": dados["arquitetura"],
        "num_classes": dados["num_classes"],
        "nomes_classes": dados["nomes_classes"],
        "data_criacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "parametros": {
            "taxa_aprendizado": dados["taxa_aprendizado"],
            "epocas_treinadas": 0
        },
        "modelo_salvo": False
    }

    with open(os.path.join(pasta, "config.json"), "w", encoding="utf-8") as f:
        json.dump(dados_completos, f, indent=4, ensure_ascii=False)
    return id_rede

def listar_redes():
    criar_pasta_base()  # garante que a pasta existe
    redes = []
    for nome_pasta in os.listdir(BASE_DIR):
        pasta = os.path.join(BASE_DIR, nome_pasta)
        config_path = os.path.join(pasta, "config.json")
        if os.path.isdir(pasta) and os.path.exists(config_path):
            with open(config_path, "r", encoding="utf-8") as f:
                dados = json.load(f)
                redes.append(dados)
    return redes

def excluir_rede(nome_rede: str) -> bool:
    pasta = os.path.join(BASE_DIR, nome_rede)
    if os.path.exists(pasta):
        try:
            import shutil
            shutil.rmtree(pasta)
            return True
        except Exception as e:
            print(f"[Erro] Ao excluir {nome_rede}: {e}")
            return False
    return False