from services.rag.query_builder import build_query
from services.rag.retriever import retrieve_documents
from services.rag.prompt_builder import build_prompt

import json
import re 

# --------------------------------------------------
# Nettoyeur de JSON
# --------------------------------------------------
def extract_json(response: str):

    """
    Extrait un JSON même si le LLM ajoute du texte.
    """

    try:
        return json.loads(response)

    except:

        # Chercher bloc JSON
        match = re.search(r"\{[\s\S]*\}", response, re.DOTALL)

        if match:

            json_str = match.group(0)

            try:
                return json.loads(json_str)

            except:
                pass

    return None

# --------------------------------------------------
# REPORT GENERATOR
# --------------------------------------------------

def generate_report(
    patient_json: dict,
    llm,
    k: int = 5
):

    print("\n🧠 GENERATING CLINICAL REPORT...\n")

    # --------------------------------------------------
    # QUERY
    # --------------------------------------------------

    query = build_query(patient_json)

    print("🔍 Generated Query:")
    print(query)

    # --------------------------------------------------
    # RETRIEVAL
    # --------------------------------------------------

    docs = retrieve_documents(

        query=query,

        tumor_type=patient_json.get("tumor_type"),

        k=k
    )

    print(f"\n📚 Retrieved Documents: {len(docs)}")

    # --------------------------------------------------
    # PROMPT
    # --------------------------------------------------

    prompt = build_prompt(

        patient_json=patient_json,

        retrieved_docs=docs
    )

    # --------------------------------------------------
    # LLM
    # --------------------------------------------------

    try:
        response = llm.invoke(prompt)

        report_json = extract_json(response)

        if report_json is None:

            return {
                "error": "Invalid JSON",
                "raw_response": response
            }

        return report_json

    except json.JSONDecodeError:

        print("\n❌ Invalid JSON returned by LLM")

        return {
            "error": "Invalid JSON response",
            "raw_response": response
        }

    except Exception as e:

        print(f"\n❌ Generation error: {e}")

        return {
            "error": str(e)
        }


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    from rag.get_llm import get_llm

    llm = get_llm()

    patient_json = {

        "tumor_present": 1,

        "confidence": 0.92,

        "tumor_type": "pituitary",

        "max_diameter_mm": 18.4,

        "location": "lower-left region"
    }

    report = generate_report(

        patient_json=patient_json,

        llm=llm
    )

    print("\n================ REPORT ================\n")

    print(json.dumps(report, indent=2, ensure_ascii=False))