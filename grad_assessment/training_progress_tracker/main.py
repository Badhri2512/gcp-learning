import json
import os
from datetime import datetime

# Define learner data dictionary
learner = {
    "name": "Arun",
    "role_target": "Junior Python / AI Agent Developer",
    "completed_days": [1, 2, 3, 4, 5, 6, 7, 8],
    "scores": {
        "python_basics": 78,
        "git": 65,
        "fastapi": 0,
        "agent_design": 0
    },
    "skills": ["python", "vscode", "git"],
    "mentor_notes": [
        {"day": 5, "note": "Needs more practice in functions"},
        {"day": 8, "note": "Good VS Code discipline"}
    ]
}


def calculate_completion_percentage(total_days=25):
    """Calculate percentage of completed training days"""
    completed = len(learner.get("completed_days", []))
    return (completed / total_days) * 100


def calculate_average_score():
    """Calculate average score from all subjects"""
    scores = learner.get("scores", {})
    if not scores:
        return 0
    total = sum(scores.values())
    count = len(scores)
    return total / count


def get_readiness_status():
    """Determine readiness status based on rules"""
    completion_pct = calculate_completion_percentage()
    avg_score = calculate_average_score()
    
    if completion_pct >= 80 and avg_score >= 75:
        return "Project Ready"
    elif completion_pct >= 50 and avg_score >= 60:
        return "Needs Guided Practice"
    else:
        return "Beginner - Continue Foundation"


def save_report_to_file(name, role, completed, completion, avg_score, status):
    """Save report to training_report.txt"""
    try:
        with open("training_report.txt", "w") as file:
            file.write("Graduate Training Report\n")
            file.write("=" * 50 + "\n")
            file.write(f"Name: {name}\n")
            file.write(f"Target Role: {role}\n")
            file.write(f"Completed Days: {completed} / 25\n")
            file.write(f"Completion: {completion:.1f}%\n")
            file.write(f"Average Score: {avg_score:.2f}\n")
            file.write(f"Readiness Status: {status}\n\n")
            file.write("Mentor Notes:\n")
            for note in learner.get("mentor_notes", []):
                file.write(f"  Day {note['day']} - {note['note']}\n")
            file.write("\nGraduate Mentoring Program - Python, VS Code, FastAPI, GCP and AI Agent Foundation\n")
        print("\n✅ Report saved to training_report.txt")
    except Exception as e:
        print(f"❌ Error saving report: {e}")


def save_learner_profile():
    """Save learner data to JSON file"""
    try:
        with open("learner_profile.json", "w") as file:
            json.dump(learner, file, indent=2)
        print("✅ Learner profile saved to learner_profile.json")
    except Exception as e:
        print(f"❌ Error saving profile: {e}")


def print_report():
    """Generate and display training report"""
    try:
        name = learner.get("name", "Unknown")
        role = learner.get("role_target", "Not specified")
        completed = len(learner.get("completed_days", []))
        completion = calculate_completion_percentage()
        avg_score = calculate_average_score()
        status = get_readiness_status()
        
        # Print to terminal
        print("\n" + "=" * 50)
        print("📊 Graduate Training Report")
        print("=" * 50)
        print(f"👤 Name: {name}")
        print(f"🎯 Target Role: {role}")
        print(f"📅 Completed Days: {completed} / 25")
        print(f"📈 Completion: {completion:.1f}%")
        print(f"📝 Average Score: {avg_score:.2f}")
        print(f"🏆 Readiness Status: {status}")
        print("\n📋 Mentor Notes:")
        for note in learner.get("mentor_notes", []):
            print(f"  📌 Day {note['day']} - {note['note']}")
        print("\n" + "=" * 50)
        print("Graduate Mentoring Program - Python, VS Code, FastAPI, GCP and AI Agent Foundation")
        print("=" * 50)
        
        # Save to file
        save_report_to_file(name, role, completed, completion, avg_score, status)
        
    except Exception as e:
        print(f"❌ Error generating report: {e}")


if __name__ == "__main__":
    # Handle missing keys safely using try/except
    try:
        print_report()
        save_learner_profile()
        print("\n✨ All tasks completed successfully!")
    except KeyError as e:
        print(f"❌ Missing key in learner data: {e}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")