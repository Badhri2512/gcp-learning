question = input("Enter your question: ").lower()

if "python" in question:
    category = "programming"
elif "gcp" in question or "cloud" in question:
    category = "cloud"
elif "git" in question or "github" in question:
    category = "tools"
elif "copilot" in question:
    category = "ai coding assistant"
else:
    category = "unknown"

print("Detected Category:", category)