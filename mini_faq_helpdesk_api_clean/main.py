from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os
from datetime import datetime
import uuid

app = FastAPI(title="Mini FAQ Helpdesk API")

# ---------- Pydantic request model ----------
class AskRequest(BaseModel):
    student_name: str
    question: str

# ---------- Helper functions for JSON ----------
def load_json(file_path, default=None):
    if default is None:
        default = []
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default

def save_json(file_path, data):
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=2)

# Ensure data directory exists
os.makedirs("data", exist_ok=True)

# Load data (with defaults if missing)
faqs = load_json("data/faq.json", [])
question_logs = load_json("data/question_logs.json", [])
tickets = load_json("data/tickets.json", [])

# ---------- Matching logic ----------
def find_faq(question):
    question_lower = question.lower()
    best_match = None
    max_score = 0
    for faq in faqs:
        keywords = [k.lower() for k in faq.get("keywords", [])]
        score = sum(1 for kw in keywords if kw in question_lower)
        if score > max_score:
            max_score = score
            best_match = faq
    return best_match if max_score > 0 else None

def generate_ticket_id():
    existing_ids = [t["ticket_id"] for t in tickets if "ticket_id" in t]
    if not existing_ids:
        return "TCKT-0001"
    numbers = [int(tid.split("-")[1]) for tid in existing_ids]
    return f"TCKT-{max(numbers) + 1:04d}"

# ---------- Endpoints ----------
@app.get("/")
def root():
    return {"app": "Mini FAQ Helpdesk API", "status": "running"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/ask")
def ask_question(request: AskRequest):
    # Validate empty question
    if not request.question or not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    # Log every question
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "student_name": request.student_name,
        "question": request.question,
        "status": "unknown"
    }

    matched = find_faq(request.question)
    if matched:
        log_entry["status"] = "answered"
        log_entry["matched_faq_id"] = matched["id"]
        question_logs.append(log_entry)
        save_json("data/question_logs.json", question_logs)
        return {
            "status": "answered",
            "student_name": request.student_name,
            "answer": matched["answer"],
            "matched_faq_id": matched["id"]
        }
    else:
        # Create ticket
        ticket_id = generate_ticket_id()
        ticket = {
            "ticket_id": ticket_id,
            "student_name": request.student_name,
            "question": request.question,
            "created_at": datetime.now().isoformat(),
            "status": "open"
        }
        tickets.append(ticket)
        save_json("data/tickets.json", tickets)

        log_entry["status"] = "ticket_created"
        log_entry["ticket_id"] = ticket_id
        question_logs.append(log_entry)
        save_json("data/question_logs.json", question_logs)

        return {
            "status": "ticket_created",
            "message": "I do not have enough information. Mentor review required.",
            "ticket_id": ticket_id
        }

@app.get("/logs")
def get_logs():
    return question_logs

@app.get("/tickets")
def get_tickets():
    return tickets