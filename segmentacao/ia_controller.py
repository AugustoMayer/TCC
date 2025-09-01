import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader
from modelos.unet import UNet
from segmentacao.datasets import SegmentationDataset
from torchvision import transforms
from tqdm import tqdm
from . import utils

def treinar_modelo(config: dict, imgs_path: str, masks_path: str, output_dir: str, batch_size=4):
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print("="*50)
    print(f"🚀 Iniciando treinamento no dispositivo: {device}")
    print(f"🧠 Rede: {config['nome']} | Arquitetura: {config['arquitetura']}")
    print(f"📦 Classes: {config['num_classes']} | Taxa de aprendizado: {config['parametros']['taxa_aprendizado']}")
    print(f"📁 Imagens: {imgs_path}")
    print(f"📁 Máscaras: {masks_path}")
    print("="*50)

    # Se máscaras forem .mat, converte para .png
    if any(f.endswith(".mat") for f in os.listdir(masks_path)):
        print("[🔄] Máscaras .mat detectadas. Convertendo para .png...")
        novo_diretorio = os.path.join(masks_path, "__convertidas__")
        utils.converter_masks_mat_para_png(masks_path, novo_diretorio)
        masks_path = novo_diretorio
        print(f"[✅] Máscaras convertidas para: {masks_path}")

    # Dataset e DataLoader
    print("[📚] Carregando dataset...")
    dataset = SegmentationDataset(imgs_path, masks_path, image_size=(256, 256))
    dataloader = DataLoader(dataset, batch_size=batch_size, shuffle=True)
    print(f"[✅] Dataset carregado com {len(dataset)} amostras.")

    # Modelo
    print("[🧱] Inicializando modelo...")
    model = UNet(num_classes=config["num_classes"]).to(device)

    # Função de perda e otimizador
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=config["parametros"]["taxa_aprendizado"])

    # Treinamento
    num_epochs = 10  # Pode virar parâmetro depois
    print(f"[🎯] Iniciando treinamento por {num_epochs} épocas...\n")
    for epoch in range(num_epochs):
        model.train()
        running_loss = 0.0
        progress = tqdm(dataloader, desc=f"Época {epoch+1}/{num_epochs}", leave=False)

        for imgs, masks in progress:
            imgs, masks = imgs.to(device), masks.to(device)

            optimizer.zero_grad()
            outputs = model(imgs)
            loss = criterion(outputs, masks)
            loss.backward()
            optimizer.step()

            running_loss += loss.item()
            progress.set_postfix({"loss": f"{loss.item():.4f}"})

        media_loss = running_loss / len(dataloader)
        print(f"[📉] Época {epoch+1}/{num_epochs} finalizada | Loss médio: {media_loss:.4f}")

    # Salvando modelo
    os.makedirs(output_dir, exist_ok=True)
    path_modelo = os.path.join(output_dir, "pesos.pth")
    torch.save(model.state_dict(), path_modelo)

    print("\n✅ Treinamento concluído com sucesso!")
    print(f"💾 Modelo salvo em: {path_modelo}")
    print("="*50)
