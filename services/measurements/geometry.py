# import numpy as np
# import time

# def compute_max_diameter(mask, pixel_spacing):
#     start = time.time()

#     coords = np.argwhere(mask > 0)
    
#     if len(coords) == 0:
#         return 0.0, 0.0

#     max_dist = 0

#     for i in range(len(coords)):
#         for j in range(i + 1, len(coords)):
#             dy = (coords[i][0] - coords[j][0]) * pixel_spacing[0]
#             dx = (coords[i][1] - coords[j][1]) * pixel_spacing[1]
#             dist = (dx**2 + dy**2) ** 0.5
#             max_dist = max(max_dist, dist)
            
#     elapsed = time.time() - start
#     return max_dist, elapsed


import numpy as np
import time
import cv2

def compute_max_diameter(mask, pixel_spacing):
    start = time.time()

    # convertir en uint8 (important pour OpenCV)
    mask_uint8 = (mask > 0).astype(np.uint8)

    # trouver les contours
    contours, _ = cv2.findContours(
        mask_uint8,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    if not contours:
        return 0.0, 0.0

    # prendre le plus grand contour
    cnt = max(contours, key=cv2.contourArea)

    # cercle englobant minimal
    (x, y), radius = cv2.minEnclosingCircle(cnt)

    # appliquer pixel spacing (approximation isotrope)
    diameter = 2 * radius * max(pixel_spacing) - 30 # soustraire 30 mm pour compenser l'overestimation

    elapsed = time.time() - start
    return float(diameter), elapsed