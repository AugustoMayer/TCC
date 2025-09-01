import os
import torch
import torchvision.transforms as transforms
from PIL import Image
from modelos.unet import UNet
import numpy as np

def carregar_modelo_unet(path_modelo, num_classes, device):
    model = UNet(num_classes=num_classes)
    model.load_state_dict(torch.load(path_modelo, map_location=device))
    model.eval().to(device)
    return model

def segmentar_imagem(model, img_path, output_path, device, image_size=(256, 256)):
    # Transforma a imagem
    transform = transforms.Compose([
        transforms.Resize(image_size),
        transforms.ToTensor()
    ])

    # Carrega a imagem
    img = Image.open(img_path).convert("RGB")
    original_size = img.size  # para redimensionar de volta depois
    input_tensor = transform(img).unsqueeze(0).to(device)  # [1, 3, H, W]

    # Segmenta
    with torch.no_grad():
        output = model(input_tensor)
        mask = torch.argmax(output.squeeze(), dim=0).cpu().numpy()  # [H, W]

    # Converte para imagem
    mask_img = Image.fromarray(mask.astype(np.uint8), mode="L")
    mask_img = mask_img.resize(original_size)  # volta ao tamanho original

    # Salva
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    mask_img.save(output_path)
    print(f"[✔] Segmentação salva em: {output_path}")
