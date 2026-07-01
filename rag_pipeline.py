from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

from google import genai
from dotenv import load_dotenv

from pathlib import Path
import os

# ==========================
# CONFIGURATION
# ==========================

SIMILARITY_THRESHOLD = 1.2

# ==========================
# LOAD ENV
# ==========================

env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env")

# ==========================
# GEMINI
# ==========================

client = genai.Client(
    api_key=GOOGLE_API_KEY
)

# ==========================
# EMBEDDINGS
# ==========================

embeddings = HuggingFaceEmbeddings(
    model_name="BAAI/bge-base-en-v1.5"
)

# ==========================
# FAISS
# ==========================

db = FAISS.load_local(
    "embeddings/faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

print("✅ FAISS loaded")


# ==========================
# LANGUAGE DETECTION
# ==========================

def detect_language(question):

    q = question.lower()

    java_keywords = [
        "java",
        "spring",
        "spring boot",
        "hibernate",
        "jpa",
        "maven",
        "gradle",
        "servlet"
    ]

    for keyword in java_keywords:
        if keyword in q:
            return "java"

    return "python"


# ==========================
# RAG GENERATION
# ==========================

def generate_code(question):

    language = detect_language(question)

    print(f"\nDetected Language: {language}")

    docs_with_scores = db.similarity_search_with_score(
        question,
        k=3,
        filter={
            "language": language
        }
    )

    if len(docs_with_scores) == 0:
        return "No relevant documents found."

    print("\n===== RETRIEVAL RESULTS =====")

    for i, (doc, score) in enumerate(docs_with_scores, start=1):
        print(f"Document {i} | Score: {score:.4f}")

    best_score = docs_with_scores[0][1]

    print(f"\nBest Score: {best_score:.4f}")

    # Hors domaine
    if best_score > SIMILARITY_THRESHOLD:
        return """
❌ Question outside the programming knowledge base.

Supported topics:
- Python
- Java
- Flask
- FastAPI
- Spring Boot
- APIs
- Algorithms
- Software Engineering
"""

    context = "\n\n".join(
        doc.page_content
        for doc, score in docs_with_scores
    )

    prompt = f"""
You are an expert software engineer specialized in {language}.

You MUST use the retrieved examples as guidance.

Retrieved Examples:
{context}

User Request:
{question}

Instructions:
- Generate clean production-ready code.
- Follow best practices.
- Return code only when possible.
- Prefer {language}.
- Do not invent unrelated technologies.
- If the request cannot be answered using the examples, clearly say no.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text