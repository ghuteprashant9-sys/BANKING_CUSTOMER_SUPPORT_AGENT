from langchain_huggingface import HuggingFaceEmbeddings


def get_embedding_models():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )
    return embeddings


# ## test


if __name__ == "__main__":

    embeddings = get_embedding_models()

    text = "How can I open a savings account?"

    vector = embeddings.embed_query(text)

    print("Embedding generated successfully!")
    print("Vector length:", len(vector))
    print("First 10 values:", vector[:10])

 