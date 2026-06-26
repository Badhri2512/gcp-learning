# IBM watsonx Mapping for Graduate Helpdesk Agent

## Terminology Mapping

| Local Project Item | IBM-style Concept | Explanation |
|-------------------|-------------------|-------------|
| FastAPI /ask endpoint | Tool / Action | The assistant can call this endpoint when it needs an answer |
| faq.json | Knowledge Source | The data used for answering known questions |
| search_faq() | Tool Function | Searches local data and returns best answer |
| create_ticket_summary() | Fallback workflow step | Creates a summary when answer is not found |
| log_question() | Audit/Logging step | Stores what the user asked and what response was given |
| detect_intent() | Intent Classifier | Determines what the user wants |
| run_helpdesk_agent() | Agent Controller | Orchestrates the entire flow |

## Agent Blueprint

- **Agent Name:** Graduate Helpdesk Agent
- **Purpose:** Help new graduates answer basic learning, onboarding, and training questions
- **Users:** New graduate trainees and mentors
- **Inputs:** User question as text
- **Outputs:** Answer, confidence level, next action
- **Knowledge Source:** faq.json
- **Tools:** search_faq(), log_question(), create_ticket_summary()
- **Fallback Rule:** If answer not found, do not guess. Create an escalation summary
- **Success Criteria:**
  - Known question returns correct answer
  - Unknown question returns safe fallback
  - Every question is logged
  - API works in Postman