# Day 4 - Flexible FAQ Search

faqs = [
    {
        "keyword": "python",
        "answer": "Python is a beginner-friendly programming language."
    },
    {
        "keyword": "gcp",
        "answer": "GCP means Google Cloud Platform."
    },
    {
        "keyword": "git",
        "answer": "Git is used to track code changes."
    },
    {
        "keyword": "copilot",
        "answer": "GitHub Copilot is an AI coding assistant in VS Code."
    },
    {
    "keyword": "watsonx",
    "answer": "IBM watsonx is an AI and data platform."
}
]

user_question = input("Ask your question: ").lower()

answer_found = False

for faq in faqs:
    if faq["keyword"] in user_question:
        print("Answer:", faq["answer"])
        answer_found = True
        break

if not answer_found:
    print("Sorry, I do not know this answer yet. Please ask your mentor.")

print("Search completed")