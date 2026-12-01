# 🏦 Banking AI Customer Support Chatbot

A modern conversational banking assistant that combines **retrieval-augmented generation (RAG)**, **Groq-powered LLM responses**, **LangGraph conversation memory**, and a **PostgreSQL-backed mock banking database**. The chatbot provides banking FAQ answers through a professional Streamlit interface while supporting account, customer, and transaction queries using LangChain tools.

> **Portfolio project:** Built as an educational banking support system with sample data. It is not connected to a real bank and must not be used for real financial decisions or sensitive information.

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C)
![LangGraph](https://img.shields.io/badge/LangGraph-0A0A0A)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?logo=postgresql&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036)

---

## ✨ Features

- **Grounded FAQ responses** using a local banking PDF and similarity retrieval
- **Retrieval-Augmented Generation** with top-3 relevant document chunks
- **Conversational memory** for each Streamlit chat session using LangGraph `InMemorySaver`
- **Account support tools** for:
  - Customer details
  - Account type and balance
  - Ordered transaction history
- **Modern dark-themed chat interface** built with Streamlit
- **Suggested questions** and one-click **New Chat** functionality
- **Response-time display** and clear security guidance
- **Sample PostgreSQL data** for safe demonstration and testing
- **Strict assistant behavior** that avoids fabricated policies, credentials, and transactions

---

## 🧰 Technology Stack

| Area | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | Groq `openai/gpt-oss-20b` |
| Agent framework | LangChain Agents |
| Conversation state | LangGraph `InMemorySaver` |
| RAG document loader | `PyPDFLoader` |
| Text splitting | LangChain Recursive Character Text Splitter |
| Embeddings | Hugging Face `sentence-transformers/all-MiniLM-L6-v2` |
| Vector database | FAISS |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Environment variables | `python-dotenv` |

> The project lists FastAPI and Uvicorn in `requirements.txt`, but the current application entry point is the Streamlit frontend and no FastAPI server is implemented in the inspected source.

---

## 🏗️ Architecture

```mermaid
flowchart LR
    U[User] --> S[Streamlit Chat UI]
    S --> A[LangChain Banking Agent]
    A --> R[FAISS Retriever]
    R --> P[Banking FAQ PDF]
    R --> C[Relevant Context]
    C --> L[Groq LLM]
    A --> T[Banking Tools]
    T --> D[PostgreSQL]
    D --> M[Customer / Account / Transaction Models]
    L --> S
```

### Request Flow

1. The user submits a question in Streamlit.
2. Streamlit assigns or preserves a unique LangGraph `thread_id` for the session.
3. The question is matched against the FAQ PDF through FAISS similarity search.
4. The three most relevant text chunks are added to the prompt.
5. The banking agent chooses whether to answer directly or call a SQL-backed tool.
6. The generated response is returned to the chat UI and retained in Streamlit session state.

---

## 📁 Project Structure

```text
CUSTOMER SUPPORT BOT/
├── apps/
│   ├── agents/
│   │   ├── banking_agent.py       # Agent, tools, prompt, RAG and conversation flow
│   │   ├── llm.py                 # Groq model configuration
│   │   └── init.py
│   ├── database/
│   │   ├── base.py                # SQLAlchemy declarative base
│   │   ├── db.py                  # PostgreSQL engine and session factory
│   │   ├── models.py              # Customer, Account and Transaction models
│   │   └── seed.py                # Sample banking record loader
│   ├── frontend/
│   │   └── streamlit.py           # Streamlit chat interface
│   ├── rag/
│   │   ├── doc_loader.py          # PDF loading and text splitting
│   │   ├── embeddings.py          # Hugging Face embedding model
│   │   ├── retriever.py           # FAISS similarity retriever
│   │   └── vector_store.py        # FAISS index creation/loading
│   └── tools/
│       ├── banking_tools.py       # SQL-backed LangChain tools
│       └── test.py                # Tool testing script
├── data/
│   ├── banking_faqs/
│   │   └── Complete Banking FAQs – India.pdf
│   └── faiss_index/
│       ├── index.faiss
│       └── index.pkl
├── testing/
│   └── test.ipynb
├── .env.example
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or newer
- PostgreSQL installed and running
- A Groq API key
- PDF support dependencies

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "CUSTOMER SUPPORT BOT"
```

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

The current source imports several supporting packages that may not be explicit in `requirements.txt`. If required by your environment, install them separately:

```bash
pip install python-dotenv sqlalchemy psycopg2-binary langchain-community langchain-huggingface langchain-text-splitters faiss-cpu pypdf sentence-transformers
```

### 4. Configure environment variables

Create `.env` from the provided example:

```bash
copy .env.example .env
```

Configure:

```env
GROQ_API_KEY=your_groq_api_key_here

DB_HOST=localhost
DB_PORT=5432
DB_NAME=banking_support_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password_here
```

Create the PostgreSQL database first:

```sql
CREATE DATABASE banking_support_db;
```

### 5. Create database tables and sample data

```bash
python -m apps.database.db
python -m apps.database.seed
```

The seed creates the sample customer:

| Field | Sample value |
|---|---|
| Name | Rahul Sharma |
| Email | `rahul@test.com` |
| Account number | `Bank101` |
| Account type | Savings |
| Balance | `24450.0` |

The account tools in the agent use email-based lookup, so sample questions should use `rahul@test.com`.

### 6. Build or load the FAQ vector database

The application automatically creates `data/faiss_index` the first time the agent is run. To manually verify the RAG components:

```bash
python -m apps.rag.doc_loader
python -m apps.rag.embeddings
python -m apps.rag.vector_store
python -m apps.rag.retriever
```

The existing FAISS index is loaded automatically when `index.faiss` is present.

---

## ▶️ Running the Application

### Streamlit web interface

```bash
streamlit run apps/frontend/streamlit.py
```

Open the local URL shown by Streamlit, typically:

```text
http://localhost:8501
```

### Terminal chatbot

```bash
python -m apps.agents.banking_agent
```

Type `exit` to end the terminal session.

### Test the database tools

```bash
python -m apps.tools.test
```

---

## 💬 Example Questions

### FAQ questions

- What documents are required to open a savings account?
- What types of loans are available?
- What are the benefits of a fixed deposit?
- How can I apply for a debit card?

### Sample account questions

- What is my customer name? Use email `rahul@test.com`.
- What is my account balance for `rahul@test.com`?
- Show the transaction history for `rahul@test.com`.

> The LLM decides which tool to call. Account identifiers should be supplied explicitly; never enter real credentials or sensitive banking information.

---

## 🔒 Security and Responsible Use

This project demonstrates an AI support workflow, but it is not production banking software.

- The database contains mock customer data only.
- The assistant is instructed not to request PIN, OTP, CVV, or passwords.
- The system should not invent interest rates, fees, or policies.
- FAQ answers depend on the quality and completeness of the source PDF.
- The agent has no ability to execute real transfers or banking transactions.
- Conversation state is stored in memory and is not persistent across process restarts.

For a production deployment, add authenticated customer lookup, encrypted secrets, server-side authorization, audit logs, rate limiting, and a protected database network.

---

## 🧪 Development Notes

- RAG retrieval uses `similarity` search with `k=3`.
- PDF chunks use a size of `500` characters and overlap of `100` characters.
- LangGraph maintains conversation context by `thread_id`.
- The Streamlit page creates a UUID for each new chat session.
- Database timestamps use SQLAlchemy `DateTime` fields.

---

## 📈 Possible Portfolio Enhancements

- Add persistent chat history and user authentication
- Deploy with Docker and a managed PostgreSQL database
- Add hybrid or metadata-filtered document retrieval
- Replace mock tools with a verified banking API abstraction
- Add automated tests with pytest
- Implement streaming LLM responses
- Add PII detection and conversational safety filters
- Add observability, model tracing, and retrieval evaluation

---

## 📄 License

Add a project license here, for example an MIT License, before publishing the repository publicly.

## 🙌 Acknowledgments

Built with Python, LangChain, LangGraph, Groq, Hugging Face sentence-transformer embeddings, FAISS, Streamlit, SQLAlchemy, and PostgreSQL.
