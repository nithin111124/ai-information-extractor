# AI Information Extractor

AI Information Extractor is a backend-focused AI application that converts **unstructured text** into **structured JSON data** using a Large Language Model (LLM).

The system is designed as a real-world backend pipeline using FastAPI, LangChain, and PostgreSQL.

---

## Features
- Accepts free-form text input
- Automatically detects text domain
- Extracts key entities as structured JSON
- Stores extracted data in PostgreSQL
- Accessible across devices on the same network

---

## Tech Stack
- **Backend:** FastAPI  
- **AI Layer:** LangChain + LLM API  
- **Database:** PostgreSQL  
- **Server:** Uvicorn  
- **Frontend:** HTML, CSS, JavaScript  

---

## Architecture
Frontend → FastAPI → LangChain + LLM → PostgreSQL


---

## How to Run

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/ai-information-extractor.git
cd ai-information-extractor

2. Create virtual environment
python -m venv venv
venv\Scripts\activate

3.Install Dependencies
pip install -r requirements.txt

4. Configure environment variables

Create a .env file:
        DB_NAME=your_database_name
        DB_USER=your_database_user
        DB_PASSWORD=your_database_password
        DB_HOST=localhost
        DB_PORT=5432

        GOOGLE_API_KEY=your_api_key

5. Create database table in PSQL

    CREATE TABLE extracted_data (
    id SERIAL PRIMARY KEY,
    raw_text TEXT,
    domain VARCHAR(100),
    entities JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

6.run program

uvicorn main:app --host 0.0.0.0 --port 8000 --reload
