from services.rag.vector_store import build_or_load_vector_db

from preprocessing.normalization import normalize_tumor_type


# --------------------------------------------------
# RETRIEVER
# --------------------------------------------------
DB = build_or_load_vector_db()


# --------------------------------------------------
# SEARCH
# --------------------------------------------------

def retrieve_documents(
    query: str,
    tumor_type: str = None,
    k: int = 3
):

    """
    Recherche dans FAISS.
    """

    db = DB

    print("\n🔍 Retrieval...")
    print(f"Query : {query}")

    # --------------------------------------------------
    # VECTOR SEARCH
    # --------------------------------------------------

    docs = db.similarity_search(
        query=query,
        k=k
    )

    print(f"📄 Documents récupérés : {len(docs)}")
    for doc in docs:
        print(doc.metadata)

    # --------------------------------------------------
    # METADATA FILTERING
    # --------------------------------------------------

    if tumor_type:

        tumor_type = normalize_tumor_type(
            tumor_type
        )

        filtered_docs = []

        for doc in docs:

            if doc.metadata.get("tumor_type") == tumor_type:
                filtered_docs.append(doc)

        docs = filtered_docs

        print(f"🎯 Après filtrage : {len(docs)}")

    return docs


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    query = """
    meningioma frontal lobe MRI follow-up treatment recommendations
    """

    docs = retrieve_documents(
        query=query,
        tumor_type="meningioma",
    )

    for i, doc in enumerate(docs):

        print(f"\n--- DOC {i} ---")
        print(doc.page_content[:500])