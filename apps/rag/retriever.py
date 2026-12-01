from apps.rag.vector_store import create_vector_store


# ## Create Retrival


def get_retriever():

    vector_store = create_vector_store()

    retriever = vector_store.as_retriever(
        search_type = "similarity",
        search_kwargs= {"k":3}
    )

    return retriever



if __name__ == "__main__":

    retriever = get_retriever()

    question = "What documents are required to open a bank account?"

    results = retriever.invoke(question)

    print("\nRelevant Banking Information:\n")

    for i, document in enumerate(results):

        print(f"\n--- RESULT {i+1} ---")

        print(document.page_content)

        print("Metadata:", document.metadata)