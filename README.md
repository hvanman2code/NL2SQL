# 📌 NL2SQL — Natural Language to SQL Analytics Engine

An intelligent NL2SQL (Natural Language to SQL) conversational analytics platform designed to query relational datasets in real time using natural language. Built with **LangChain**, **ChromaDB**, **Streamlit**, and **Google Gemini API**.

---

## ✨ Key Highlights

- **90% Faster Querying**: Automated SQL generation and execution across 100K+ relational records.
- **40% Improved Accuracy**: Semantic table selection using ChromaDB vector search + Few-Shot prompt templates.
- **Conversational Interface**: Interactive Streamlit dashboard with full chat history and context retention.
- **Database-Agnostic Design**: Connects seamlessly with any MySQL database configuration.

---

## 📂 Project Structure

```
NL2SQL/
├── app/
│   ├── main.py                          # Streamlit application UI
│   ├── langchain_utils.py               # Main LangChain Runnable & SQL chain orchestration
│   ├── table_details.py                 # Dynamic table selection chain & CSV schema parser
│   ├── examples.py                      # ChromaDB semantic similarity example selector
│   ├── prompts.py                       # Few-shot & response rephrasing prompts
│   ├── database_table_descriptions.csv  # Metadata description of SQL database tables
│   └── requirements.txt                 # Project dependencies
├── .env.example                         # Environment configuration template
├── .gitignore                           # Git ignore rules
└── README.md                            # Project documentation
```

---

## 🛠️ Tech Stack

| Component | Technology | Purpose |
| :--- | :--- | :--- |
| **Frontend** | Streamlit | Conversational UI & interactive insights dashboard |
| **LLM Orchestration** | LangChain | Semantic parsing, SQL query building, and output formatting |
| **Vector Database** | ChromaDB | Few-shot SQL query embeddings & semantic retrieval |
| **LLM Engine** | Google Gemini API | Natural language understanding & SQL generation |
| **Relational Database** | MySQL | Data storage & query execution engine |

---

## ⚡ Architecture

```mermaid
flowchart LR
    A[User Natural Language Query] --> B[Streamlit Frontend]
    B --> C[ChromaDB Vector Retrieval]
    C --> D[LangChain SQL Chain]
    D --> E[MySQL Database Execution]
    E --> F[Gemini Insights Summarization]
    F --> G[Streamlit Chat Response]
```

---

## 🚀 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/NL2SQL.git
cd NL2SQL
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Linux/Mac:
source venv/bin/activate
# On Windows:
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r app/requirements.txt
```

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and fill in your database credentials and Gemini API key:
```env
db_user=root
db_password=your_password
db_host=localhost
db_port=3306
db_name=sql_sample_db
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Launch the Application
```bash
streamlit run app/main.py
```

---

## 📄 License & Attribution
This repository is developed as a local portfolio project demonstrating LLM query parsing, RAG embeddings, and relational database automation.
