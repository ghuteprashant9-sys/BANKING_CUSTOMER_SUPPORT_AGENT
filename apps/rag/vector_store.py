from pathlib import Path


from apps.rag.doc_loader import load_documents, split_documents
from apps.rag.embeddings import get_embedding_models
from langchain_community.vectorstores import FAISS


BASE_DIR = Path(__file__).resolve().parents[2]
FAISS_PATH = BASE_DIR / "data" / "faiss_index"
FAISS_PATH.mkdir(parents=True, exist_ok=True)


def create_vector_store():
    # ## Embedding Model
    embeddings = get_embedding_models()

    if (FAISS_PATH / "index.faiss").exists():
        print("Loading existing FAISS database...")
        vector_store = FAISS.load_local(
            str(FAISS_PATH),
            embeddings,
            allow_dangerous_deserialization=True,
        )
    else:
        # ## Loading PDF doc
        documents = load_documents()

        # ## Docs to chunks
        chunks = split_documents(documents)

        # ## FAISS
        vector_store = FAISS.from_documents(
            documents=chunks,
            embedding=embeddings,
        )
        vector_store.save_local(str(FAISS_PATH))
        print("FAISS database saved successfully!")

    return vector_store


# ## test
if __name__ == "__main__":
    vector_store = create_vector_store()

    print("FAISS vector database created successfully!")
    print("Total vectors:", vector_store.index.ntotal)





