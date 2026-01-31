from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
import psycopg2
import os
import json

from extractor import extract_info

# --------------------------------------------------
# Load environment variables
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# FastAPI app
# --------------------------------------------------
app = FastAPI(title="AI Information Extractor")

# --------------------------------------------------
# Enable CORS (for frontend & mobile access)
# --------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # Hackathon/demo purpose
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --------------------------------------------------
# Database connection
# --------------------------------------------------
conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)
cursor = conn.cursor()

# --------------------------------------------------
# Request model
# --------------------------------------------------
class PromptInput(BaseModel):
    text: str

# --------------------------------------------------
# Root route
# --------------------------------------------------
@app.get("/")
def root():
    return {
        "status": "API is running",
        "message": "AI Information Extractor backend"
    }

# --------------------------------------------------
# Core processing endpoint
# --------------------------------------------------
@app.post("/process")
def process_text(data: PromptInput):
    # Extract information using AI
    result = extract_info(data.text)

    # Store result in PostgreSQL
    cursor.execute(
        """
        INSERT INTO extracted_data (raw_text, domain, entities)
        VALUES (%s, %s, %s)
        """,
        (
            data.text,
            result.get("domain"),
            json.dumps(result.get("entities", {}))
        )
    )
    conn.commit()

    # Return AI output
    return result
import socket
if __name__ == "__main__":
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)

    print("\n🚀 AI Education Extractor running!")
    print(f"🖥️  Laptop:  http://localhost:8000")
    print(f"📱 Mobile:   http://{local_ip}:8000\n")

    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=False
    )