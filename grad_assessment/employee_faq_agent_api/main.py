from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import List, Optional
import json
import os
from datetime import datetime
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Employee FAQ Agent API",
    description="Beginner helpdesk agent for employee questions",
    version="1.0.0"
)

# Request model
class QuestionRequest(BaseModel):
    question: str

# Response model
class AgentResponse(BaseModel):
    question: str
    intent: str
    answer: str
    confidence: str
    next_action: str


def load_faqs():
    """Load FAQ data from JSON file"""
    try:
        with open("data/faqs.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        logger.error("FAQs file not found")
        return []
    except json.JSONDecodeError:
        logger.error("Invalid JSON in FAQs file")
        return []


def log_question(question: str, intent: str, answer: str, confidence: str, next_action: str):
    """Log every question to question_logs.json"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "intent": intent,
        "answer": answer,
        "confidence": confidence,
        "next_action": next_action
    }
    
    try:
        # Load existing logs
        if os.path.exists("data/question_logs.json"):
            with open("data/question_logs.json", "r", encoding="utf-8") as file:
                logs = json.load(file)
        else:
            logs = []
        
        # Add new log
        logs.append(log_entry)
        
        # Save logs
        with open("data/question_logs.json", "w", encoding="utf-8") as file:
            json.dump(logs, file, indent=2)
            
        logger.info(f"Question logged: {question[:30]}...")
        
    except Exception as e:
        logger.error(f"Error logging question: {e}")


def detect_intent(question: str, faqs: List[dict]):
    """Detect intent from question text"""
    question_lower = question.lower()
    
    for faq in faqs:
        # Check question match
        if faq["question"].lower() in question_lower or question_lower in faq["question"].lower():
            return faq["intent"], faq["answer"], "high"
        
        # Check tags match
        for tag in faq.get("tags", []):
            if tag.lower() in question_lower:
                return faq["intent"], faq["answer"], "medium"
    
    return "unknown", "I couldn't find an answer to your question.", "low"


def search_faq(question: str, faqs: List[dict]):
    """Search FAQ for matching question"""
    question_lower = question.lower()
    for faq in faqs:
        if question_lower in faq["question"].lower() or faq["question"].lower() in question_lower:
            return faq
    return None


def create_ticket_summary(question: str):
    """Create escalation ticket summary"""
    return {
        "issue": question,
        "category": "unresolved",
        "priority": "medium",
        "escalation_reason": "Question not found in FAQ database",
        "timestamp": datetime.now().isoformat()
    }


def run_agent(question: str):
    """Main agent workflow"""
    # Validate empty question
    if not question or question.strip() == "":
        return AgentResponse(
            question=question,
            intent="error",
            answer="Please provide a valid question.",
            confidence="low",
            next_action="error_validation"
        )
    
    # Load FAQs
    faqs = load_faqs()
    if not faqs:
        return AgentResponse(
            question=question,
            intent="system_error",
            answer="FAQ database is currently unavailable.",
            confidence="low",
            next_action="escalate"
        )
    
    # Detect intent
    intent, answer, confidence = detect_intent(question, faqs)
    
    # Determine next action
    if confidence in ["high", "medium"]:
        next_action = "answer_user"
        final_answer = answer
    else:
        # Create escalation ticket
        ticket = create_ticket_summary(question)
        final_answer = f"Question escalated. Ticket created: {ticket['timestamp']}"
        next_action = "escalate"
    
    # Log the question
    log_question(question, intent, final_answer, confidence, next_action)
    
    return AgentResponse(
        question=question,
        intent=intent,
        answer=final_answer,
        confidence=confidence,
        next_action=next_action
    )


@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """Check application status"""
    return {
        "status": "healthy",
        "service": "Employee FAQ Agent API",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/faqs", response_model=List[dict])
async def get_all_faqs():
    """Return all FAQs"""
    faqs = load_faqs()
    if not faqs:
        raise HTTPException(status_code=404, detail="No FAQs found")
    return faqs


@app.post("/agent/ask", response_model=AgentResponse)
async def ask_question(request: QuestionRequest):
    """Process user question and return agent response"""
    try:
        response = run_agent(request.question)
        return response
    except Exception as e:
        logger.error(f"Error processing question: {e}")
        raise HTTPException(status_code=500, detail="Internal server error")


@app.get("/logs")
async def get_question_logs():
    """Return logged questions"""
    try:
        if os.path.exists("data/question_logs.json"):
            with open("data/question_logs.json", "r", encoding="utf-8") as file:
                logs = json.load(file)
            return {"logs": logs, "count": len(logs)}
        else:
            return {"logs": [], "count": 0, "message": "No logs found"}
    except Exception as e:
        logger.error(f"Error reading logs: {e}")
        raise HTTPException(status_code=500, detail="Error reading logs")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Employee FAQ Agent API",
        "docs": "/docs",
        "endpoints": ["/health", "/faqs", "/agent/ask", "/logs"]
    }