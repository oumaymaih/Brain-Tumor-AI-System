from services.rag.fewshots import (
    GLIOMA_FEWSHOTS,
    PITUITARY_FEWSHOTS,
    MENINGIOMA_FEWSHOTS
)


from preprocessing.normalization import normalize_tumor_type



def build_prompt(patient_json, retrieved_docs):

    # --------------------------------------------------
    # CONTEXT
    # --------------------------------------------------

    if retrieved_docs:

        context_parts = []

        for doc in retrieved_docs:

            context_parts.append(f"""
Section: {doc.metadata.get("section", "")}

Priority: {doc.metadata.get("priority", "")}

Clinical Guideline:
{doc.page_content}
""")

        context = "\n\n".join(context_parts)

    else:

        context = "No relevant clinical context found."


    tumor_type =  normalize_tumor_type(patient_json.get("tumor_type"))
    if tumor_type == "glioma":
        few_shots = GLIOMA_FEWSHOTS

    elif tumor_type == "pituitary":
        few_shots = PITUITARY_FEWSHOTS

    elif tumor_type == "meningioma":
        few_shots = MENINGIOMA_FEWSHOTS

    else:
        few_shots = "No example reports available."
    # --------------------------------------------------
    # PROMPT
    # --------------------------------------------------

    prompt = f"""
You are a clinical AI assistant specialized in neuro-oncology.

The tumor classification is already established.
Do NOT diagnose.
Do NOT reclassify tumors.
Do NOT invent information.

Your task:
1. Describe findings from structured patient data
2. Generate a brief clinical impression
3. Generate concise guideline-based recommendations

Use cautious medical language:
- may
- could
- suggestive of
- compatible with

Retrieved Clinical Context:
{context}

Patient Data:
{patient_json}

Use the following examples as style guidance only.
Do not copy them.

Example Clinical Reports:
{few_shots}

Return ONLY valid JSON:

{{
  "findings": "...",
  "impression": "...",
  "recommendations": [
    "...",
    "..."
  ]
}}
"""

    return prompt



# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    fake_docs = []

    patient_json = {
        "tumor_type": "glioma",
        "max_diameter_mm": 24,
        "location": "frontal lobe"
    }

    prompt = build_prompt(
        patient_json=patient_json,
        retrieved_docs=fake_docs
    )

    print(prompt)