import numpy as np

def binarize_mask(mask):
    return (mask > 0).astype(np.uint8)

def compute_area(mask, pixel_spacing):
    pixel_area = pixel_spacing[0] * pixel_spacing[1]
    return np.sum(mask > 0) * pixel_area