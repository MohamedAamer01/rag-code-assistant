from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-base-en-v1.5"
)

db = FAISS.load_local(
    "embeddings/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)


def search(query, k=3):
    docs = db.similarity_search(query, k=k)

    print("\nRESULTS\n")

    for i, doc in enumerate(docs, start=1):
        print("=" * 50)
        print(f"Result {i}")
        print(doc.page_content[:1000])


if __name__ == "__main__":
    search("create a flask api")