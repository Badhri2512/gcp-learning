from datetime import datetime
from typing import Any, Dict, List


def calculate_metrics(data: Dict[str, Any]) -> Dict[str, Any]:
    """Calculate dashboard metrics from the student task data."""
    tasks = data.get("daily_tasks", [])
    student = data.get("student", {})
    total_days = int(student.get("total_days", max(len(tasks), 1)))

    completed = [task for task in tasks if str(task.get("status", "pending")).lower() == "completed"]
    in_progress = [task for task in tasks if str(task.get("status", "pending")).lower() == "in_progress"]
    pending = [task for task in tasks if str(task.get("status", "pending")).lower() == "pending"]

    scored_tasks = [task for task in tasks if isinstance(task.get("score", 0), (int, float)) and float(task.get("score", 0)) > 0]
    avg_score = (sum(float(task.get("score", 0)) for task in scored_tasks) / len(scored_tasks)) if scored_tasks else 0

    topic_scores: Dict[str, List[float]] = {}
    for task in scored_tasks:
        topic = str(task.get("topic", "General"))
        topic_scores.setdefault(topic, []).append(float(task.get("score", 0)))

    topic_average_scores = {topic: (sum(scores) / len(scores)) for topic, scores in topic_scores.items()} if topic_scores else {}
    strongest_topic = max(topic_average_scores.items(), key=lambda item: item[1])[0] if topic_average_scores else "N/A"
    weakest_topic = min(topic_average_scores.items(), key=lambda item: item[1])[0] if topic_average_scores else "N/A"

    low_score_tasks = [task for task in tasks if float(task.get("score", 0) or 0) < 60 and str(task.get("status", "pending")).lower() != "pending"]

    return {
        "total_days": total_days,
        "completed_days": len(completed),
        "in_progress_days": len(in_progress),
        "pending_days": len(pending),
        "completion_rate": (len(completed) / total_days * 100) if total_days > 0 else 0,
        "average_score": avg_score,
        "strongest_topic": strongest_topic,
        "weakest_topic": weakest_topic,
        "strongest_score": topic_average_scores.get(strongest_topic, 0),
        "weakest_score": topic_average_scores.get(weakest_topic, 0),
        "low_score_tasks": low_score_tasks,
        "status_counts": {
            "completed": len(completed),
            "in_progress": len(in_progress),
            "pending": len(pending),
        },
    }


def generate_readiness_report(data: Dict[str, Any]) -> str:
    """Generate a text-based readiness report for mentor review."""
    metrics = calculate_metrics(data)
    student = data.get("student", {})

    report = []
    report.append("=" * 60)
    report.append("GRADUATE READINESS REPORT")
    report.append("=" * 60)
    report.append(f"\nStudent: {student.get('name', 'N/A')}")
    report.append(f"Target Role: {student.get('target_role', 'N/A')}")
    report.append(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append("\n" + "-" * 40)
    report.append("PROGRESS SUMMARY")
    report.append("-" * 40)
    report.append(f"Completed Days: {metrics['completed_days']} / {metrics['total_days']}")
    report.append(f"Completion Rate: {metrics['completion_rate']:.1f}%")
    report.append(f"Average Score: {metrics['average_score']:.1f}%")
    report.append("\n" + "-" * 40)
    report.append("STRENGTHS & WEAKNESSES")
    report.append("-" * 40)
    report.append(f"Strongest Topic: {metrics['strongest_topic']} ({metrics['strongest_score']:.1f}%)")
    report.append(f"Weakest Topic: {metrics['weakest_topic']} ({metrics['weakest_score']:.1f}%)")

    if metrics["low_score_tasks"]:
        report.append("\n" + "-" * 40)
        report.append("AREAS NEEDING IMPROVEMENT (< 60%)")
        report.append("-" * 40)
        for task in metrics["low_score_tasks"]:
            report.append(f"Day {task['day']}: {task['topic']} - Score: {task.get('score', 0)}%")
            if task.get("mentor_remarks"):
                report.append(f"  Remarks: {task['mentor_remarks']}")

    report.append("\n" + "-" * 40)
    report.append("READINESS ASSESSMENT")
    report.append("-" * 40)

    if metrics["completion_rate"] >= 80 and metrics["average_score"] >= 75:
        status = "READY FOR PROJECT WORK"
    elif metrics["completion_rate"] >= 50 and metrics["average_score"] >= 60:
        status = "NEEDS GUIDED PRACTICE"
    else:
        status = "CONTINUE FOUNDATION"

    report.append(f"Status: {status}")
    report.append("\n" + "=" * 60)
    return "\n".join(report)


def generate_export_data(data: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Generate exportable task data for JSON or CSV downloads."""
    export = []
    for task in data.get("daily_tasks", []):
        export.append(
            {
                "day": task.get("day"),
                "task_id": task.get("task_id", ""),
                "topic": task.get("topic", ""),
                "skill_area": task.get("skill_area", ""),
                "status": task.get("status", "pending"),
                "score": task.get("score", 0),
                "mentor_remarks": task.get("mentor_remarks", ""),
                "screenshots": ", ".join(task.get("screenshots", [])),
            }
        )
    return export