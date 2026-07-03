from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.agent_tools import run_agent
from app.data_loader import load_json_data

# Paths
LOGS_PATH = "data/question_logs.json"

app = FastAPI(
    title="Cloud-Ready Helpdesk Agent",
    description="Enterprise helpdesk agent ready for cloud deployment",
    version="1.0.0"
)

class QuestionRequest(BaseModel):
    question: str

class AgentResponse(BaseModel):
    question: str
    intent: str
    answer: str
    confidence: str
    next_action: str

@app.get("/")
async def root():
    return {
        "service": "Cloud-Ready Helpdesk Agent",
        "status": "running",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "helpdesk-agent"}

@app.post("/agent/ask", response_model=AgentResponse)
async def ask_question(request: QuestionRequest):
    try:
        result = run_agent(request.question)
        return AgentResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/logs")
async def get_logs():
    logs = load_json_data(LOGS_PATH)
    return {"logs": logs, "count": len(logs)}