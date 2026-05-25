def normalize_tumor_type(tumor_type):

    if not tumor_type:
        return ""

    mapping = {
        "gliome": "glioma",
        "glioma": "glioma",

        "méningiome": "meningioma",
        "meningioma": "meningioma",

        "pituitaire": "pituitary",
        "pituitary": "pituitary"
    }

    tumor_type = tumor_type.lower().strip()

    return mapping.get(
        tumor_type,
        tumor_type
    )