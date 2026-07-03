import json
from pathlib import Path
from typing import Any, Dict, List

DATA_FILE = Path(__file__).resolve().parent / "data" / "sample_data.json"


def create_default_data() -> Dict[str, Any]:
    """Create a default dataset if the JSON file does not exist."""
    return {
        "student": {
            "name": "New Student",
            "target_role": "Python Developer",
            "start_date": "2026-06-01",
            "total_days": 30,
        },
        "skills": ["Python", "Git", "FastAPI", "GCP", "AI Agents"],
        "daily_tasks": [
            {
                "day": 1,
                "task_id": "day-01",
                "topic": "Tech Setup",
                "skill_area": "Python",
                "status": "completed",
                "score": 85,
                "mentor_remarks": "Good setup, all tools installed",
                "screenshots": [],
            },
            {
                "day": 2,
                "task_id": "day-02",
                "topic": "Variables and Data Types",
                "skill_area": "Python",
                "status": "completed",
                "score": 78,
                "mentor_remarks": "Needs more practice with dictionaries",
                "screenshots": [],
            },
            {
                "day": 3,
                "task_id": "day-03",
                "topic": "Conditions",
                "skill_area": "Python",
                "status": "completed",
                "score": 82,
                "mentor_remarks": "Good understanding of if/else",
                "screenshots": [],
            },
            {
                "day": 4,
                "task_id": "day-04",
                "topic": "Loops",
                "skill_area": "Python",
                "status": "completed",
                "score": 75,
                "mentor_remarks": "Needs practice with nested loops",
                "screenshots": [],
            },
            {
                "day": 5,
                "task_id": "day-05",
                "topic": "Functions",
                "skill_area": "Python",
                "status": "completed",
                "score": 80,
                "mentor_remarks": "Needs improvement with concept clarity",
                "screenshots": [],
            },
            {
                "day": 6,
                "task_id": "day-06",
                "topic": "Git Basics",
                "skill_area": "Git",
                "status": "completed",
                "score": 88,
                "mentor_remarks": "Strong Git workflow and commit habits",
                "screenshots": [],
            },
            {
                "day": 7,
                "task_id": "day-07",
                "topic": "JSON and Files",
                "skill_area": "Python",
                "status": "pending",
                "score": 0,
                "mentor_remarks": "Not started",
                "screenshots": [],
            },
        ],
    }


def ensure_data_shape(data: Dict[str, Any]) -> Dict[str, Any]:
    """Ensure the in-memory data model has the expected structure."""
    if not isinstance(data, dict):
        data = {}

    data.setdefault("student", create_default_data()["student"])
    data.setdefault("skills", create_default_data()["skills"])
    data.setdefault("daily_tasks", [])

    if not isinstance(data["student"], dict):
        data["student"] = create_default_data()["student"]
    if not isinstance(data["skills"], list):
        data["skills"] = create_default_data()["skills"]
    if not isinstance(data["daily_tasks"], list):
        data["daily_tasks"] = []

    for task in data["daily_tasks"]:
        if not isinstance(task, dict):
            continue
        task.setdefault("task_id", f"day-{task.get('day', '')}")
        task.setdefault("skill_area", "Python")
        task.setdefault("screenshots", [])
        task.setdefault("mentor_remarks", "")
        task.setdefault("status", "pending")
        task.setdefault("score", 0)

    return data


def load_data() -> Dict[str, Any]:
    """Load the JSON data file or create a new dataset."""
    try:
        if DATA_FILE.exists():
            with open(DATA_FILE, "r", encoding="utf-8") as handle:
                data = json.load(handle)
            return ensure_data_shape(data)

        data = create_default_data()
        save_data(data)
        return data
    except json.JSONDecodeError:
        print("Error: Invalid JSON file. Creating default data.")
        return create_default_data()


def save_data(data: Dict[str, Any]) -> bool:
    """Save the current in-memory data model back to JSON."""
    try:
        data = ensure_data_shape(data)
        with open(DATA_FILE, "w", encoding="utf-8") as handle:
            json.dump(data, handle, indent=4, ensure_ascii=False)
        return True
    except Exception as exc:
        print(f"Error saving data: {exc}")
        return False


def update_task(data: Dict[str, Any], day: int, updates: Dict[str, Any]) -> bool:
    """Update an existing task by day number."""
    for task in data.get("daily_tasks", []):
        if task.get("day") == day:
            task.update(updates)
            return save_data(data)
    return False


def add_task(data: Dict[str, Any], task: Dict[str, Any]) -> bool:
    """Append a new task to the dataset after basic normalization."""
    normalized = ensure_data_shape(data)
    normalized.setdefault("daily_tasks", [])
    normalized["daily_tasks"].append(task)
    return save_data(normalized)


def filter_tasks(data: Dict[str, Any], **filters) -> List[Dict[str, Any]]:
    """Filter tasks by day, topic, status, skill area, score range, or a search term."""
    tasks = data.get("daily_tasks", [])
    result = tasks.copy()

    for key, value in filters.items():
        if value in (None, "", [], {}):
            continue

        if key == "status" and value != "All":
            result = [task for task in result if str(task.get("status", "pending")).lower() == str(value).lower()]
        elif key == "score_min":
            result = [task for task in result if float(task.get("score", 0) or 0) >= float(value)]
        elif key == "score_max":
            result = [task for task in result if float(task.get("score", 0) or 0) <= float(value)]
        elif key == "day":
            result = [task for task in result if task.get("day") == int(value)]
        elif key == "topic":
            result = [
                task
                for task in result
                if str(value).lower() in str(task.get("topic", "")).lower()
                or str(value).lower() in str(task.get("skill_area", "")).lower()
            ]
        elif key == "skill_area":
            result = [task for task in result if str(task.get("skill_area", "")).lower() == str(value).lower()]
        elif key == "search":
            query = str(value).lower()
            result = [
                task
                for task in result
                if query in str(task.get("topic", "")).lower()
                or query in str(task.get("skill_area", "")).lower()
                or query in str(task.get("mentor_remarks", "")).lower()
            ]

    return result