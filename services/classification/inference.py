import torch
import torch.nn.functional as F
from PIL import Image

from services.classification.model import ClassificationModel
from preprocessing.classification_preprocessing import classification_transform


CLASS_NAMES = [
    "glioma",
    "meningioma",
    "pituitary",
    "no_tumor"
]


MODEL_PATH = "models/classification/convnext_modeladopte.pth"


model = ClassificationModel(MODEL_PATH)


def predict_classification(image_path):

    image = Image.open(image_path).convert("L")

    image = classification_transform(image)

    image = image.unsqueeze(0).to(model.device)

    with torch.no_grad():

        logits = model(image)

        probs = F.softmax(logits, dim=1)

        confidence, pred = torch.max(probs, 1)

    tumor_type = CLASS_NAMES[pred.item()]

    result = {
        "tumor_present": tumor_type != "no_tumor",
        "confidence": float(confidence),
        "tumor_type": tumor_type
    }

    return result