import torch
import torch.nn as nn
import segmentation_models_pytorch as smp


class SegmentationModel(nn.Module):

    def __init__(self, model_path):

        super().__init__()

        self.device = "cuda" if torch.cuda.is_available() else "cpu"

        self.model = smp.UnetPlusPlus(
            encoder_name="efficientnet-b3",
            encoder_weights="imagenet",
            in_channels=3,
            classes=1,
            activation=None
        )

        state_dict = torch.load(model_path, map_location=self.device)

        self.model.load_state_dict(state_dict)

        self.model.to(self.device)
        self.model.eval()

    def forward(self, x):
        return self.model(x)