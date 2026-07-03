from typing import Tuple


def validate_student_name(name: str) -> Tuple[bool, str]:
    """Validate student name is not empty."""
    if not name or not name.strip():
        return False, "Student name cannot be empty"
    if len(name.strip()) < 2:
        return False, "Student name must be at least 2 characters"
    return True, ""


def validate_score(score: int) -> Tuple[bool, str]:
    """Validate score is between 0 and 100."""
    try:
        score_int = int(score)
        if 0 <= score_int <= 100:
            return True, ""
        return False, "Score must be between 0 and 100"
    except (ValueError, TypeError):
        return False, "Score must be a valid number"


def validate_status(status: str) -> Tuple[bool, str]:
    """Validate status is one of the allowed values."""
    allowed = ["pending", "in_progress", "completed"]
    if status in allowed:
        return True, ""
    return False, f"Status must be one of: {', '.join(allowed)}"


def validate_day(day: int) -> Tuple[bool, str]:
    """Ensure the selected day is present and valid."""
    try:
        day_int = int(day)
    except (TypeError, ValueError):
        return False, "Day must be a valid number"

    if day_int < 1:
        return False, "Day is required and must be at least 1"
    return True, ""


def validate_task_id(task_id: str, existing_ids: list[str] | None = None) -> Tuple[bool, str]:
    """Ensure the task id is not empty and not duplicated."""
    if not task_id or not str(task_id).strip():
        return False, "Task ID is required"

    normalized = str(task_id).strip()
    existing = existing_ids or []
    if normalized in existing:
        return False, "Task ID already exists"
    return True, ""