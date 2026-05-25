# from inputs.loader import load_mask
# from utils.validator import (
#     validate_classification,
#     validate_attention,
#     validate_segmentation
# )

# from processing.mask import binarize_mask, compute_area
# from processing.geometry import compute_max_diameter
# from processing.location import compute_location
# from processing.attention_analysis import analyze_attention

# from config.constants import DEFAULT_PIXEL_SPACING

# from new_rag_pipeline.utils.normalization import normalize_tumor_type


# def aggregate(classification_json, attention_json, segmentation_json):

#     # validation
#     validate_classification(classification_json)
#     validate_attention(attention_json)
#     validate_segmentation(segmentation_json)

#     # load mask
#     mask_path = segmentation_json["mask_path"]
#     mask = load_mask(mask_path)
#     mask = binarize_mask(mask)

#     # pixel spacing (2D)
#     pixel_spacing = segmentation_json.get(
#         "pixel_spacing",
#         DEFAULT_PIXEL_SPACING
#     )

#     # computations
#     area = compute_area(mask, pixel_spacing)
#     diameter, time = compute_max_diameter(mask, pixel_spacing)
#     location = compute_location(mask)

#     attention_summary = analyze_attention(
#         attention_json["attention_map_path"]
#     )

#     # RETURN JSON (dict)
#     result = {
#         "tumor_present": classification_json["tumor_present"],
#         "confidence": classification_json["confidence"],
#         "tumor_type": normalize_tumor_type(
#             classification_json["tumor_type"]
#         ),
#         "area": float(area),
#         "max_diameter_mm": float(diameter),

#         "location": location,
#         "attention_summary": attention_summary,
#     }

#     return result




from preprocessing.loader import load_mask

from core.validators.validator import (
    validate_classification,
    validate_segmentation
)

from services.measurements.mask import (
    binarize_mask,
    compute_area
)

from services.measurements.geometry import compute_max_diameter
from services.measurements.location import compute_location

from core.config.constants import DEFAULT_PIXEL_SPACING

from preprocessing.normalization import normalize_tumor_type


def aggregate_results(classification_json, segmentation_json):

    # validation
    validate_classification(classification_json)
    validate_segmentation(segmentation_json)

    # load mask
    mask_path = segmentation_json["mask_path"]

    mask = load_mask(mask_path)
    mask = binarize_mask(mask)

    # pixel spacing
    pixel_spacing = segmentation_json.get(
        "pixel_spacing",
        DEFAULT_PIXEL_SPACING
    )

    tumor_present = classification_json["tumor_present"]
    tumor_type = normalize_tumor_type(
    classification_json["tumor_type"]
)

    # sécurité logique
    if not tumor_present:
        tumor_type = "no_tumor"

    # no tumor case
    if tumor_present:

        area = compute_area(
            mask,
            pixel_spacing
        )

        diameter, processing_time = compute_max_diameter(
            mask,
            pixel_spacing
        )

        location = compute_location(mask)

    else:

        area = 0.0
        diameter = 0.0
        location = "none"

    # final result
    result = {
        "tumor_present": tumor_present,

        "confidence": float(
            classification_json["confidence"]
        ),

        "tumor_type": tumor_type,

        "area": float(area),

        "max_diameter_mm": float(diameter),

        "location": location
    }

    return result