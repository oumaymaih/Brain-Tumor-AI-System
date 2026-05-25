import cv2
import numpy as np
import torch


IMAGE_SIZE = 384


def preprocess_segmentation(image_path):

    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

    if image is None:
        raise ValueError("Image introuvable")

    image = cv2.resize(image, (IMAGE_SIZE, IMAGE_SIZE))

    image = image.astype("float32") / 255.0

    # 3 canaux
    image = np.stack([image, image, image], axis=-1)

    # tensor
    image = torch.from_numpy(image).permute(2, 0, 1).unsqueeze(0)

    return image