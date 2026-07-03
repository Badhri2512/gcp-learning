import json

def load_progress(file_path):
    """Load JSON data; return empty list if error."""
    try:
        with open(file_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ Error: learner_progress.json not found.")
        return []
    except json.JSONDecodeError:
        print("❌ Error: learner_progress.json has invalid JSON.")
        return []

def display_records(records):
    """Print all day records."""
    if not records:
        return
    print("\n📚 All Day Records")
    print("-" * 50)
    for rec in records:
        status = "✅ Completed" if rec["completed"] else "⏳ Pending"
        print(f"Day {rec['day']}: {rec['topic']} | {status} | Score: {rec['score']}")
        print(f"   Tasks: {', '.join(rec['tasks'])}")
        print(f"   Mentor: {rec['mentor_remarks']}")
        print("-" * 50)

def calculate_summary(records):
    """Return total, completed, pending, average, lowest day."""
    total = len(records)
    if total == 0:
        return 0, 0, 0, 0.0, None
    completed = sum(1 for r in records if r["completed"])
    pending = total - completed
    avg = sum(r["score"] for r in records) / total
    lowest = min(records, key=lambda x: x["score"])
    return total, completed, pending, avg, lowest

def get_learning_status(avg):
    if avg >= 85:
        return "Excellent"
    elif avg >= 70:
        return "Good"
    else:
        return "Needs Practice"

def print_pending_topics(records):
    pending = [r for r in records if not r["completed"]]
    if pending:
        print("\n⏳ Pending Topics:")
        for r in pending:
            print(f"  - Day {r['day']}: {r['topic']}")
    else:
        print("✅ All days completed!")

def save_summary(records, total, completed, pending, avg, status, lowest):
    summary = {
        "total_days": total,
        "completed_days": completed,
        "pending_days": pending,
        "average_score": round(avg, 1),
        "learning_status": status,
        "lowest_score_day": {
            "day": lowest["day"],
            "topic": lowest["topic"],
            "score": lowest["score"]
        } if lowest else None,
        "pending_topics": [{"day": r["day"], "topic": r["topic"]}
                           for r in records if not r["completed"]]
    }
    with open("learning_summary.json", "w") as f:
        json.dump(summary, f, indent=2)
    print("✅ Summary saved to learning_summary.json")

def main():
    records = load_progress("learner_progress.json")
    if not records:
        return
    display_records(records)
    total, completed, pending, avg, lowest = calculate_summary(records)
    status = get_learning_status(avg)
    print("\n📊 Graduate Learning Tracker")
    print("-" * 30)
    print(f"Total Days: {total}")
    print(f"Completed Days: {completed}")
    print(f"Pending Days: {pending}")
    print(f"Average Score: {avg:.1f}")
    print(f"Learning Status: {status}")
    if lowest:
        print(f"\n🔽 Lowest Score Day: Day {lowest['day']} - {lowest['topic']} (Score: {lowest['score']})")
        print("   Suggestion: Revise this topic and try again.")
    print_pending_topics(records)
    save_summary(records, total, completed, pending, avg, status, lowest)

if __name__ == "__main__":
    main()