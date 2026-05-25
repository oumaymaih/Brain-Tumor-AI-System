def validate_classification(data):
    required = ["tumor_present", "confidence", "tumor_type"]
    for key in required:
        if key not in data:
            raise ValueError(f"Missing {key}")

# def validate_attention(data):
#     if "attention_map_path" not in data:
#         raise ValueError("Missing attention_map_path")

def validate_segmentation(data):
    if "mask_path" not in data:
        raise ValueError("Missing mask_path")
