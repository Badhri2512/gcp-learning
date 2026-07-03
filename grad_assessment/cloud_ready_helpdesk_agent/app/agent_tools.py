from typing import Dict, Any, Tuple
from datetime import datetime
from app.data_loader import load_json_data, append_to_json

# Knowledge base paths
FAQS_PATH = "data/faqs.json"
LOGS_PATH = "data/question_logs.json"

def search_faq(question: str) -> Tuple[str, str, str]:
    """Search FAQ database for matching question"""
    faqs = load_json_data(FAQS_PATH)
    question_lower = question.lower()
    
    for faq in faqs:
        # Check exact or partial match
        if question_lower in faq["question"].lower() or faq["question"].lower() in question_lower:
            return faq["intent"], faq["answer"], "high"
        
        # Check tags
        for tag in faq.get("tags", []):
            if tag.lower() in question_lower:
                return faq["intent"], faq["answer"], "medium"
    
    return "unknown", "", "low"

def create_escalation_summary(question: str) -> Dict[str, Any]:
    """Create escalation summary for unanswered questions"""
    return {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "category": "unresolved",
        "priority": "medium",
        "assigned_to": "support_team",
        "status": "pending"
    }

def log_interaction(question: str, intent: str, answer: str, confidence: str, next_action: str) -> bool:
    """Log every interaction"""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "intent": intent,
        "answer": answer,
        "confidence": confidence,
        "next_action": next_action
    }
    return append_to_json(LOGS_PATH, log_entry)

def validate_question(question: str) -> bool:
    """Validate question input"""
    return bool(question and question.strip())

def run_agent(question: str) -> Dict[str, Any]:
    """Main agent controller"""
    # Validate input
    if not validate_question(question):
        return {
            "question": question,
            "intent": "error",
            "answer": "Please provide a valid question.",
            "confidence": "low",
            "next_action": "error_validation"
        }
    
    # Search FAQ
    intent, answer, confidence = search_faq(question)
    
    # Determine next action
    if confidence in ["high", "medium"] and answer:
        next_action = "answer_user"
        final_answer = answer
    else:
        # Fallback - escalate
        escalation = create_escalation_summary(question)
        final_answer = f"Question escalated to support team. Ticket: {escalation['timestamp']}"
        next_action = "escalate"
    
    # Log interaction
    log_interaction(question, intent, final_answer, confidence, next_action)
    
    return {
        "question": question,
        "intent": intent,
        "answer": final_answer,
        "confidence": confidence,
        "next_action": next_action
    }