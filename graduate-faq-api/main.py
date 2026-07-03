from fastapi import FastAPI
import json

app = FastAPI()

# Load FAQ data
with open('faq.json', 'r') as f:
    FAQS = json.load(f)

@app.get("/")
def home():
    return {"message": "Graduate FAQ API"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/ask")
def ask_question(question: dict):
    user_question = question.get("question", "").lower()
    
    # Search FAQ
    for item in FAQS:
        if user_question in item["question"].lower():
            return {"answer": item["answer"]}
    
    return {"answer": "I don't know. Please contact your mentor."}