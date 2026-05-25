import json
from PIL import Image
import numpy as np

def load_json(data):
    return data  # déjà dict

def load_mask(mask_path):
    mask = np.array(Image.open(mask_path))
    return mask
