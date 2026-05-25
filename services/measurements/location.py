import numpy as np

def compute_location(mask):
    coords = np.argwhere(mask > 0)

    if len(coords) == 0:
        return "unknown"

    y_mean = coords[:, 0].mean()
    x_mean = coords[:, 1].mean()

    h, w = mask.shape

    vertical = "upper" if y_mean < h / 2 else "lower"
    horizontal = "left" if x_mean < w / 2 else "right"

    return f"{vertical}-{horizontal} region"
