import os
from PIL import Image
from torch.utils.data import Dataset
import torchvision.transforms as transforms
import torch

class SegmentationDataset(Dataset):
    def __init__(self, imagens_dir, mascaras_dir, image_size=(256, 256)):
        self.imagens_dir = imagens_dir
        self.mascaras_dir = mascaras_dir
        self.image_size = image_size

        self.imagens = sorted([
            f for f in os.listdir(imagens_dir)
            if f.lower().endswith(('.png', '.jpg', '.jpeg'))
        ])

        self.mascaras = sorted([
            f for f in os.listdir(mascaras_dir)
            if f.lower().endswith(('.png', '.jpg', '.jpeg'))
        ])

        assert len(self.imagens) == len(self.mascaras), "Número de imagens e máscaras não coincide!"

        self.img_transform = transforms.Compose([
            transforms.Resize(image_size),
            transforms.ToTensor()
        ])

        self.mask_transform = transforms.Compose([
            transforms.Resize(image_size, interpolation=Image.NEAREST),
            transforms.PILToTensor(),  # mantém inteiros!
        ])

    def __len__(self):
        return len(self.imagens)

    def __getitem__(self, idx):
        img_path = os.path.join(self.imagens_dir, self.imagens[idx])
        mask_path = os.path.join(self.mascaras_dir, self.mascaras[idx])

        img = Image.open(img_path).convert("RGB")
        mask = Image.open(mask_path).convert("L")  # imagem em tons de cinza

        img = self.img_transform(img)
        mask = self.mask_transform(mask).squeeze(0).long()  # shape: [H, W], tipo: long

        return img, mask
