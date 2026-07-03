import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from data_store import create_default_data, load_data, update_task, filter_tasks
from validators import validate_student_name, validate_score, validate_status
from report_generator import calculate_metrics, generate_readiness_report


def test_default_data_structure():
    data = create_default_data()
    assert data["student"]["name"] == "New Student"
    assert isinstance(data["daily_tasks"], list)


def test_student_name_validation():
    valid, msg = validate_student_name("Ava")
    assert valid is True and msg == ""

    invalid, msg = validate_student_name(" ")
    assert invalid is False
    assert "empty" in msg.lower()


def test_score_validation():
    valid, msg = validate_score(75)
    assert valid is True and msg == ""

    invalid, msg = validate_score(101)
    assert invalid is False and "between 0 and 100" in msg.lower()


def test_status_validation():
    valid, msg = validate_status("completed")
    assert valid is True and msg == ""

    invalid, msg = validate_status("done")
    assert invalid is False


def test_update_task_changes_data():
    data = load_data()
    original = data["daily_tasks"][0].copy()
    success = update_task(data, 1, {"status": "completed", "score": 92, "mentor_remarks": "Updated"})
    assert success is True
    task = next(task for task in data["daily_tasks"] if task["day"] == 1)
    assert task["score"] == 92
    assert task["mentor_remarks"] == "Updated"
    update_task(data, 1, original)


def test_filter_tasks_by_status_and_topic():
    data = load_data()
    filtered = filter_tasks(data, status="completed", topic="Git")
    assert len(filtered) >= 1
    assert all(task.get("status") == "completed" for task in filtered)


def test_metrics_calculation():
    data = load_data()
    metrics = calculate_metrics(data)
    assert metrics["total_days"] >= 1
    assert metrics["completed_days"] >= 0
    assert "weakest_topic" in metrics


def test_readiness_report_contains_weak_topics():
    data = load_data()
    report = generate_readiness_report(data)
    assert "GRADUATE READINESS REPORT" in report
    assert "WEAKNESSES" in report


def test_sample_data_file_exists():
    assert Path(ROOT / "data" / "sample_data.json").exists()
