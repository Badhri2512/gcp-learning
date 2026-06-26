# Graduate Helpdesk Agent - Design Document

## Agent Name
Graduate Helpdesk Agent

## Purpose
Help new graduates answer basic learning, onboarding, and training questions.

## Target Users
- New graduate trainees
- Mentors

## User Inputs
- Text-based questions

## Expected Outputs
- Answer to the question
- Confidence level (high/medium/low)
- Next action (answer_user | escalate)

## Knowledge Sources
- FAQ JSON file (local)
- HR portal (future)
- Learning portal (future)

## Tools / Actions
1. `search_faq(question)` - Search local FAQ data
2. `detect_intent(question)` - Classify user intent
3. `log_question(question, answer)` - Log all questions
4. `create_escalation(question)` - Create summary for unknown questions
5. `send_to_mentor(summary)` - Future feature

## Supported Intents
| Intent | Description | Example Question |
|--------|-------------|------------------|
| leave_policy | Questions about leave | "How do I apply for leave?" |
| training_help | Questions about training | "Where is my training plan?" |
| password_help | Password reset help | "I forgot my password" |
| onboarding_help | Onboarding questions | "What is onboarding?" |
| benefits_help | Benefits questions | "What are the benefits?" |

## Fallback Rule
If answer is not found or intent is unknown:
- Do NOT guess
- Create an escalation summary
- Log the question
- Return safe fallback response

## Security Rules
1. Do not expose sensitive personal data
2. Only use approved FAQ data
3. Log all questions for audit

## Success Criteria
- [ ] Known questions return correct answers
- [ ] Unknown questions return safe fallback
- [ ] Every question is logged
- [ ] API works in Postman
- [ ] Cloud Run deployment works

## Test Cases
| Test Case | Input | Expected Intent | Expected Answer |
|-----------|-------|-----------------|-----------------|
| Leave | "How do I apply for leave?" | leave_policy | "Please apply leave in HR portal" |
| Training | "Where is my training plan?" | training_help | "Your training plan is in learning portal" |
| Password | "I forgot my password" | password_help | "Use password reset page" |
| Onboarding | "What is onboarding?" | onboarding_help | "Complete onboarding checklist" |
| Benefits | "What are the benefits?" | benefits_help | "Benefits in employee portal" |
| Unknown | "Who is my manager?" | unknown | "I don't know yet. Escalating..." |
| Empty | "" | error | "Question cannot be empty" |
