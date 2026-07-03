from fastapi import FastAPI
from pydantic import BaseModel
import json

app = FastAPI()

class AskRequest(BaseModel):
    question: str

def load_faq():
    with open("faq.json", "r", encoding="utf-8") as f:
        return json.load(f)

def search_faq(user_question: str):
    faqs = load_faq()
    q = user_question.lower()

    for item in faqs:
        if item["question"] in q:
            return item["answer"]

    return None

@app.get("/")
def home():
    return {"message": "FAQ API running"}

@app.post("/ask")
def ask(req: AskRequest):
    answer = search_faq(req.question)

    if answer:
        return {
            "status": "answered",
            "answer": answer
        }

    return {
        "status": "not_found",
        "answer": "No matching FAQ found"
    }