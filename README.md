# Endee-Based RAG (Retrieval-Augmented Generation) System

## 📌 Overview
This project demonstrates a **Retrieval-Augmented Generation (RAG)** system using **Endee** as the vector database.  
Text documents are embedded into vector representations, stored using vector-search logic inspired by Endee, and retrieved using semantic similarity for AI-powered question answering.

---

## 🧠 Architecture
User Query  
↓  
Embedding Model  
↓  
Endee Vector Database  
↓  
Top-K Similarity Search  
↓  
Context-Aware Answer  

---

## 🚀 Features
- Semantic vector search
- Endee-based similarity retrieval
- RAG pipeline implementation
- FastAPI backend
- Optional Streamlit frontend

---

## 🛠️ Tech Stack
- Python
- Endee (Vector Database)
- Sentence Transformers
- FastAPI
- NumPy
- Streamlit

---

## 📁 Project Structure
app/
├── main.py
├── embeddings.py
├── endee_client.py
├── rag.py
frontend/
├── app.py
scripts/
├── ingest.py
data.json
requirements.txt
README.md


---

## ⚙️ Installation

### 1️⃣ Clone Repository
```bash
git clone https://github.com/<Vishwanath-254>/endee-rag-system.git
cd endee-rag-system

2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

📥 Data Ingestion
python scripts/ingest.py

🔍 Run the Application
Start API
uvicorn app.main:app --reload

Example Query
http://127.0.0.1:8000/ask?question=What%20is%20Endee?