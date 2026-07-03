from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent_controller import run_helpdesk_agent
import json

app = FastAPI(title="Graduate Helpdesk Agent")

# Request model
class QuestionRequest(BaseModel):
    question: str

@app.get("/")
def home():
    return {"message": "Graduate Helpdesk Agent API"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/agent/ask")
def ask_agent(request: QuestionRequest):
    """Process a question through the helpdesk agent"""
    try:
        result = run_helpdesk_agent(request.question)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/logs")
def get_logs():
    """Retrieve all logs"""
    try:
        with open("logs.json", "r") as f:
            logs = json.load(f)
        return {"logs": logs}
    except FileNotFoundError:
        return {"logs": []}

@app.get("/faq")
def get_faq():
    """Retrieve all FAQ data"""
    try:
        with open("faq.json", "r") as f:
            faq = json.load(f)
        return {"faq": faq}
    except FileNotFoundError:
        return {"faq": []}