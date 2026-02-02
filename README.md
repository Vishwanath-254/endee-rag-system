# Endee-Based Semantic Search & RAG System

## 📌 Overview

This project implements a **Retrieval-Augmented Generation (RAG)** system using **Endee** as the vector database.  
It enables semantic search and context-aware question answering by combining vector similarity search with AI-based response generation.

The system demonstrates a practical AI/ML use case where vector search is the core component.

---

## 🚀 Project Objective

- Use **Endee** as a vector database
- Implement **Semantic Search & RAG**
- Provide an end-to-end runnable AI/ML project
- Host the complete solution on GitHub with proper documentation

---

## ✨ Key Features

- Vector embedding generation
- Endee-powered vector storage and retrieval
- Semantic search based on similarity
- RAG pipeline for intelligent question answering
- FastAPI backend for API access

---

## 🧠 Architecture

User Query
↓
Embedding Model
↓
Endee Vector Database
↓
Top-K Relevant Documents
↓
RAG Logic / AI Response


---

## 🛠️ Tech Stack

- Python
- FastAPI
- Endee Vector Database
- Sentence Transformers
- NumPy
- Optional frontend (Streamlit / Web UI)

---

## 📁 Project Structure

endee-rag-system/
│
├── app/
│ ├── main.py
│ ├── embeddings.py
│ ├── endee_client.py
│ └── rag.py
│
├── scripts/
│ └── ingest.py
│
├── frontend/
│ └── app.py
│
├── data.json
├── requirements.txt
├── README.md
└── venv/


---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Vishwanath-254/endee-rag-system.git
cd endee-rag-system
2️⃣ Create Virtual Environment
python -m venv venv
Activate it:

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
3️⃣ Install Dependencies
pip install -r requirements.txt
📥 Data Ingestion
Run the ingestion script to load documents into Endee:

python scripts/ingest.py
▶️ Run the Application
Start the FastAPI server:

uvicorn app.main:app --reload
Server will run at:

http://127.0.0.1:8000/ask?question=What%20is%20Endee?
🔍 Usage Examples
Semantic Search
http://127.0.0.1:8000/search?q=vector+database
RAG Question Answering
http://127.0.0.1:8000/ask?question=What+is+Endee