# 🚀 RAG-Based Python & Java Code Generation Assistant

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red.svg)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Database-green.svg)
![Gemini](https://img.shields.io/badge/Google-Gemini%202.5%20Flash-blueviolet.svg)
![License](https://img.shields.io/badge/License-Educational-lightgrey.svg)

A **Retrieval-Augmented Generation (RAG)** application that generates **Python** and **Java** code using a local **FAISS vector database**, **HuggingFace embeddings**, and **Google Gemini 2.5 Flash**.

Instead of relying solely on a Large Language Model (LLM), the assistant first retrieves the most relevant programming examples from a local knowledge base before generating accurate and context-aware code.

---

# 📌 Overview

This project implements a complete **Retrieval-Augmented Generation (RAG)** pipeline specialized for programming assistance.

The workflow combines semantic search with a Large Language Model to improve code generation quality.

The assistant currently supports:

- ✅ Python
- ✅ Java

Questions unrelated to programming are automatically rejected.

---

# 🏗️ System Architecture

<p align="center">
<img src="screens/project_structure.png" width="100%">
</p>

The application follows these steps:

1. User submits a programming question.
2. Detect the programming language.
3. Generate query embeddings using **BAAI/bge-base-en-v1.5**.
4. Search the FAISS vector database.
5. Filter retrieved documents using metadata.
6. Retrieve the Top-K most relevant chunks.
7. Build the prompt.
8. Generate code with **Google Gemini 2.5 Flash**.
9. Return the generated response through the Streamlit interface.

---

# ✨ Features

- 🔍 Retrieval-Augmented Generation (RAG)
- 💻 Python and Java code generation
- 🧠 Semantic search with FAISS
- 🤗 HuggingFace embeddings
- ⚡ Google Gemini 2.5 Flash integration
- 🎨 Interactive Streamlit interface
- 📚 Local programming knowledge base
- 🌐 Automatic programming language detection
- 🚫 Rejects out-of-scope questions

---

# 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Backend Development |
| Streamlit | Web Interface |
| FAISS | Vector Database |
| HuggingFace Embeddings | Semantic Embeddings |
| LangChain | RAG Pipeline |
| Google Gemini 2.5 Flash | Code Generation |
| RecursiveCharacterTextSplitter | Document Chunking |

---

# 📂 Project Structure

```text
RAGProject/
│
├── api/
│
├── data/
│   ├── python_examples.txt
│   └── java_examples.txt
│
├── embeddings/
│   └── faiss_index/
│       ├── index.faiss
│       └── index.pkl
│
├── screens/
│   ├── image.png
│   ├── screen2.png
│   ├── screen3.png
│   └── project_structure.png
│
├── app.py
├── chatbot.py
├── rag_pipeline.py
├── retriever.py
├── vector_store.py
├── detect_metadonnees.py
├── test_final.py
├── README.md
├── .env
└── requirements.txt
```

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/your-username/RAGProject.git
cd RAGProject
```

---

## 2. Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure the Gemini API Key

Create a `.env` file:

```env
GOOGLE_API_KEY=YOUR_API_KEY
```

---

## 5. Build the Vector Database

```bash
python vector_store.py
```

This script:

- Reads the programming datasets
- Splits documents into chunks
- Generates embeddings
- Builds the FAISS index

---

## 6. Run the application

```bash
streamlit run app.py
```

Then open:

```
http://localhost:8501
```

---

# 📖 Knowledge Base

The knowledge base currently contains two datasets:

```text
data/
├── python_examples.txt
└── java_examples.txt
```

Each document is:

- Split into chunks
- Embedded using HuggingFace embeddings
- Indexed in FAISS

---

# 🔄 RAG Pipeline

```text
User Question
      │
      ▼
Language Detection
      │
      ▼
Embedding Generation
      │
      ▼
FAISS Similarity Search
      │
      ▼
Metadata Filtering
      │
      ▼
Top-K Retrieval
      │
      ▼
Prompt Construction
      │
      ▼
Gemini 2.5 Flash
      │
      ▼
Generated Response
```

---

# 🖥️ Application Screenshots

## Home Page

<p align="center">
<img src="screens/image.png" width="95%">
</p>

---

## Code Generation Example

<p align="center">
<img src="screens/screen2.png" width="95%">
</p>

---

## Out-of-Scope Question Detection

<p align="center">
<img src="screens/screen3.png" width="95%">
</p>

---

# 📚 Supported Topics

The assistant can answer questions related to:

- Python
- Java
- Flask
- FastAPI
- Spring Boot
- REST APIs
- Algorithms
- Object-Oriented Programming
- Data Structures
- Software Engineering

Questions outside the programming domain are intentionally rejected.

---

# 🔍 How Retrieval Works

The retrieval process relies on **semantic similarity** instead of keyword matching.

Workflow:

- Generate the query embedding
- Perform FAISS similarity search
- Apply metadata filtering
- Retrieve the Top-K relevant chunks
- Augment the prompt
- Generate the final response with Gemini

---

# 🎯 Future Improvements

- Support additional programming languages
- PDF and documentation ingestion
- Conversation memory
- Code explanation mode
- Syntax highlighting
- Docker deployment
- GitHub repository indexing
- Multi-file project support

---

# 🎥 Demo

Watch the project demo here:

**https://drive.google.com/file/d/1nvrkd9VCYYetXKOMUuZSJMFZ4Vfv1dzk/view?usp=sharing**

---

# 👨‍💻 Author

**Mohamed Aamer**

Master's Student in Artificial Intelligence & Data Science

Interested in:

- Artificial Intelligence
- Retrieval-Augmented Generation (RAG)
- Large Language Models (LLMs)
- Machine Learning
- Data Science
- Software Engineering

---

# 📄 License

This project is intended for **educational and research purposes**.