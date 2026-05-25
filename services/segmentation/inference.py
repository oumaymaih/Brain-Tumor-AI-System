import os
import cv2
import torch
import numpy as np

from services.segmentation.model import SegmentationModel
from preprocessing.segmentation_preprocessing import preprocess_segmentation


MODEL_PATH = "C:/Users/info/OneDrive/Desktop/TumorAI_System/TumorAI_System/models/segmentation/unetplusplus_efficientnetb3_imagenet_best.pth"

model = SegmentationModel(MODEL_PATH)


def predict_segmentation(image_path):

    image = preprocess_segmentation(image_path).to(model.device)

    with torch.no_grad():

        logits = model(image)

        probs = torch.sigmoid(logits)

        mask = probs.squeeze().cpu().numpy()

    binary_mask = (mask > 0.5).astype(np.uint8)

    # création dossier output
    os.makedirs("data/outputs/masks", exist_ok=True)

    # sauvegarde masque
    filename = os.path.basename(image_path)

    filename_no_ext = os.path.splitext(filename)[0]

    mask_filename = f"{filename_no_ext}_mask.png"

    mask_path = os.path.join(
        "data/outputs/masks",
        mask_filename
    )
    
    mask_path = mask_path.replace("\\", "/")

    cv2.imwrite(
        mask_path,
        binary_mask * 255
    )

    result = {
        "mask_path": mask_path,
        "pixel_spacing": [1.0, 1.0]
    }

    return result