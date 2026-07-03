import json
from datetime import datetime

LOG_FILE = "logs.json"
FAQ_FILE = "faq.json"

# Load FAQ from file
def load_faq():
    try:
        with open(FAQ_FILE, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        # If file doesn't exist, use default data
        default_faq = [
            {"question": "How do I apply leave?", "answer": "Apply leave in the HR portal."},
            {"question": "Where is my training plan?", "answer": "Open the learning portal."}
        ]
        with open(FAQ_FILE, 'w') as f:
            json.dump(default_faq, f, indent=4)
        return default_faq

FAQS = load_faq()

# TOOL 1: Search FAQ
def search_faq(question):
    """Search the FAQ data for a matching question"""
    q = question.lower().strip()
    
    # First try exact match
    for item in FAQS:
        if q == item["question"].lower():
            return item["answer"]
    
    # Then try keyword matching (only match if significant words appear)
    common_words = {"what", "how", "where", "who", "when", "why", "is", "are", "am", 
                    "do", "does", "my", "your", "for", "to", "the", "of", "and"}
    
    for item in FAQS:
        faq_q = item["question"].lower()
        q_words = set(q.split())
        q_keywords = {word for word in q_words if len(word) > 3 and word not in common_words}
        faq_words = set(faq_q.split())
        faq_keywords = {word for word in faq_words if len(word) > 3 and word not in common_words}
        
        if q_keywords & faq_keywords:
            return item["answer"]
    
    return None

# TOOL 2: Create escalation summary
def create_ticket_summary(question):
    return f"Escalation needed for question: {question}"

# TOOL 3: Log the question
def log_question(question, answer, next_action):
    log = {
        "question": question,
        "answer": answer,
        "next_action": next_action,
        "created_at": datetime.now().isoformat()
    }
    
    try:
        with open(LOG_FILE, 'r') as f:
            logs = json.load(f)
    except FileNotFoundError:
        logs = []
    
    logs.append(log)
    with open(LOG_FILE, 'w') as f:
        json.dump(logs, f, indent=4)
    
    print(f"✅ Logged: {question}")
    return log

# TOOL 4: Detect intent
def detect_intent(question):
    q = question.lower()
    
    if "leave" in q or "holiday" in q:
        return "leave_policy"
    elif "training" in q or "learn" in q:
        return "training_help"
    elif "password" in q or "login" in q:
        return "password_help"
    elif "onboarding" in q or "join" in q:
        return "onboarding_help"
    elif "benefits" in q or "insurance" in q:
        return "benefits_help"
    else:
        return "unknown"

# MAIN AGENT CONTROLLER
def run_helpdesk_agent(question):
    """Main agent function that uses tools to process questions"""
    
    if not question or question.strip() == "":
        return {
            "error": "Question cannot be empty",
            "answer": "Please ask a valid question.",
            "next_action": "ask_user"
        }
    
    intent = detect_intent(question)
    answer = search_faq(question)
    
    if answer:
        next_action = "answer_user"
        confidence = "high"
    else:
        answer = create_ticket_summary(question)
        next_action = "escalate"
        confidence = "low"
    
    log_question(question, answer, next_action)
    
    return {
        "intent": intent,
        "answer": answer,
        "confidence": confidence,
        "next_action": next_action
    }