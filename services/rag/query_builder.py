# --------------------------------------------------
# CLINICAL QUERY BUILDER
# --------------------------------------------------
from sympy import true

from preprocessing.normalization import normalize_tumor_type


def build_query(patient_json: dict) -> str:

    """
    Construit une requête clinique riche
    à partir des données patient.
    """

    query_parts = []

    # --------------------------------------------------
    # TUMOR TYPE
    # --------------------------------------------------

    tumor_type =  normalize_tumor_type(patient_json.get("tumor_type"))

    if tumor_type:
        query_parts.append(f"{tumor_type} tumor")

    # --------------------------------------------------
    # LOCATION
    # --------------------------------------------------

    location = patient_json.get("location")

    if location:
        query_parts.append(f"located in the {location}")

    # --------------------------------------------------
    # SIZE
    # --------------------------------------------------

    size = patient_json.get("max_diameter_mm")

    if size:
        query_parts.append(f"tumor size {size} mm")

    # --------------------------------------------------
    # CONFIDENCE
    # --------------------------------------------------

    confidence = patient_json.get("confidence")

    if confidence:
        query_parts.append(f"confidence level {confidence}")

    # --------------------------------------------------
    # CLINICAL INTENT
    # --------------------------------------------------

    query_parts.extend([

        "clinical recommendations",

        "MRI follow-up",

        "treatment considerations",

        "management guidelines",

        "radiological assessment",

        "monitoring strategy"
    ])

    # --------------------------------------------------
    # FINAL QUERY
    # --------------------------------------------------

    final_query = " ".join(query_parts)

    return final_query


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    patient_json = {
    "tumor_present": true,
    "confidence": 0.88,
    "tumor_type": "glioma",
    "area": 3785.0,
    "max_diameter_mm": 80.28433227539062,
    "location": "lower-left region"
} 
    query = build_query(patient_json)

    print("\n🧠 GENERATED CLINICAL QUERY:\n")
    print(query)