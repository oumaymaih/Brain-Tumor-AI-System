from langchain_huggingface import HuggingFaceEmbeddings


# --------------------------------------------------
# EMBEDDING MODEL
# --------------------------------------------------

EMBEDDING_MODEL_NAME = "sentence-transformers/all-mpnet-base-v2"


def get_embedding_model():
    """
    Retourne le modèle d'embedding utilisé
    pour le retrieval clinique.
    """

    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME,
        model_kwargs={
            "device": "cpu"   # change en "cuda" si GPU
        },
        encode_kwargs={
            "normalize_embeddings": True
        }
    )

    print(f"✅ Embedding model chargé : {EMBEDDING_MODEL_NAME}")

    return embeddings


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    model = get_embedding_model()

    text = "glioma frontal lobe MRI follow-up"

    vector = model.embed_query(text)

    print(f"Vector size : {len(vector)}")
    