import torch
import torch.nn as nn
import timm


class ClassificationModel(nn.Module):

    def __init__(self, model_path):

        super().__init__()

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.model = timm.create_model(
            "convnext_tiny",
            pretrained=False,
            num_classes=4
        )

        self.model.load_state_dict(
            torch.load(model_path, map_location=self.device)
        )

        self.model.to(self.device)
        self.model.eval()

    def forward(self, x):

        return self.model(x)