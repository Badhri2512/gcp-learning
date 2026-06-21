from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional
import json
from pathlib import Path

app = FastAPI(title="Graduate FAQ Helpdesk API")

FAQ_FILE = Path("faq.json")


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    status: str
    answer: str
    matched_question: Optional[str] = None


def load_faqs():
    if not FAQ_FILE.exists():
        return []

    with open(FAQ_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def clean_text(value):
    return value.lower().strip()


def search_faq(user_question):
    faqs = load_faqs()
    cleaned_user_question = clean_text(user_question)

    for item in faqs:
        faq_question = clean_text(item["question"])

        if faq_question in cleaned_user_question or cleaned_user_question in faq_question:
            return item

    return None


def log_question(question, answer):
    # 👇 THIS PRINT LINE TELLS US IF THE FUNCTION RUNS
    print("🔥 LOGGING FUNCTION RAN!")
    
    with open("question_logs.txt", "a", encoding="utf-8") as file:
        file.write(f"Question: {question}\n")
        file.write(f"Answer: {answer}\n")
        file.write("---\n")


@app.get("/")
def home():
    return {"message": "Graduate FAQ Helpdesk API is running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/ask", response_model=AskResponse)
def ask_question(request: AskRequest):
    result = search_faq(request.question)

    if result:
        log_question(request.question, result["answer"])

        return AskResponse(
            status="answered",
            answer=result["answer"],
            matched_question=result["question"]
        )

    log_question(request.question, "No matching FAQ found")

    return AskResponse(
        status="not_found",
        answer="No matching FAQ found",
        matched_question=None
    )