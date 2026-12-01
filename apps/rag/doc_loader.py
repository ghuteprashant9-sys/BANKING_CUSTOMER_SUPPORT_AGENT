from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter


# ## Project Root Directory

base_dir = Path(__file__).resolve().parents[2]

# ## PDF file path

File_path = base_dir / "data" / "banking_faqs" / "Complete Banking FAQs – India.pdf"


# ## Loading Doc

def load_documents():

    loader = PyPDFLoader(str(File_path))
    documents = loader.load()
    return documents


# ## Chunking

def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = text_splitter.split_documents(documents)
    return chunks


# ## Result


if __name__ == "__main__":

    documents = load_documents()

    print("Total PDF pages loaded:", len(documents))

    chunks = split_documents(documents)

    print("Total chunks created:", len(chunks))

    for i, chunk in enumerate(chunks):

        print(f"\n--- CHUNK {i+1} ---")

        print(chunk.page_content)

        print("Metadata:", chunk.metadata)
        