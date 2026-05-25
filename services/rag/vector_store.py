import json
from pathlib import Path

from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document

from services.rag.embedding_model import get_embedding_model

from preprocessing.normalization import normalize_tumor_type
# --------------------------------------------------
# CONFIG
# --------------------------------------------------

DATA_DIR = Path(
    "C:/Users/info/OneDrive/Desktop/Tumor - Detection/new_rag_pipeline/data/json"
)

VECTOR_DB_PATH = Path(
    "C:/Users/info/OneDrive/Desktop/Tumor - Detection/new_rag_pipeline/data/faiss_vector_db"
)


# --------------------------------------------------
# LOAD DOCUMENTS
# --------------------------------------------------

def load_all_chunks():

    all_docs = []

    for file in DATA_DIR.glob("*.json"):

        with open(file, "r", encoding="utf-8") as f:
            chunks = json.load(f)

        for chunk in chunks:

            # --------------------------------------------------
            # ENRICHED TEXT FOR BETTER EMBEDDING
            # --------------------------------------------------

            enriched_text = f"""
Tumor Type: { normalize_tumor_type(chunk.get("tumor_type", "")) }

Section: {chunk.get("section", "")}

Priority: {chunk.get("priority", "")}

Clinical Recommendation:
{chunk.get("text", "")}
"""

            doc = Document(
                page_content=enriched_text,

                metadata={
                    "tumor_type": normalize_tumor_type(chunk.get("tumor_type", "")),
                    "section": chunk.get("section", ""),
                    "priority": chunk.get("priority", ""),
                    "source": file.name
                }
            )

            all_docs.append(doc)

    print(f"📄 Documents chargés : {len(all_docs)}")

    return all_docs


# --------------------------------------------------
# BUILD OR LOAD VECTOR DB
# --------------------------------------------------

def build_or_load_vector_db():

    embeddings = get_embedding_model()

    # --------------------------------------------------
    # LOAD EXISTING DB
    # --------------------------------------------------

    if VECTOR_DB_PATH.exists():

        try:

            db = FAISS.load_local(
                VECTOR_DB_PATH,
                embeddings,
                allow_dangerous_deserialization=True
            )

            print(f"📂 Vector DB chargée ({db.index.ntotal} vecteurs)")

            return db

        except Exception as e:

            print(f"❌ Erreur chargement DB : {e}")
            print("🔄 Reconstruction de la DB...")

    # --------------------------------------------------
    # BUILD DB
    # --------------------------------------------------

    docs = load_all_chunks()

    db = FAISS.from_documents(
        docs,
        embeddings
    )

    db.save_local(VECTOR_DB_PATH)

    print(f"✅ Vector DB créée avec {len(docs)} documents")

    return db


# --------------------------------------------------
# TEST
# --------------------------------------------------

if __name__ == "__main__":

    db = build_or_load_vector_db()