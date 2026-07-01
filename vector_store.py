from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_documents():

    documents = []

    with open(
        "data/python_examples.txt",
        "r",
        encoding="utf-8"
    ) as f:

        python_text = f.read()

    with open(
        "data/java_examples.txt",
        "r",
        encoding="utf-8"
    ) as f:

        java_text = f.read()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,
        chunk_overlap=80
    )

    # Python chunks
    python_chunks = splitter.split_text(
        python_text
    )

    for chunk in python_chunks:

        documents.append(
            Document(
                page_content=chunk,
                metadata={
                    "language": "python"
                }
            )
        )

    # Java chunks
    java_chunks = splitter.split_text(
        java_text
    )

    for chunk in java_chunks:

        documents.append(
            Document(
                page_content=chunk,
                metadata={
                    "language": "java"
                }
            )
        )

    return documents


def build_vector_store():

    docs = load_documents()

    print(f"Documents: {len(docs)}")

    embeddings = HuggingFaceEmbeddings(
        model_name="BAAI/bge-base-en-v1.5"
    )

    db = FAISS.from_documents(
        docs,
        embeddings
    )

    db.save_local(
        "embeddings/faiss_index"
    )

    print("✅ Vector store rebuilt")


if __name__ == "__main__":
    build_vector_store()