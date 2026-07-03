import streamlit as st
import pandas as pd
import json
import plotly.express as px

from data_store import load_data, save_data, update_task, filter_tasks, add_task
from report_generator import calculate_metrics, generate_readiness_report, generate_export_data
from validators import (validate_student_name, validate_score, validate_status,
                        validate_day, validate_task_id)

st.set_page_config(page_title="MentorTrack Pro", page_icon="📊", layout="wide")

if "data" not in st.session_state:
    st.session_state.data = load_data()

st.sidebar.title("📊 MentorTrack Pro")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigate",
    ["📊 Dashboard", "👤 Student Profile", "📝 Daily Activities", "📈 Assessment Report"],
)

if page == "📊 Dashboard":
    st.title("📊 Learning Dashboard")
    data = st.session_state.data
    metrics = calculate_metrics(data)

    col1, col2, col3, col4, col5 = st.columns(5)
    with col1:
        st.metric("Completed Days", f"{metrics['completed_days']}/{metrics['total_days']}")
    with col2:
        st.metric("Pending Days", metrics["pending_days"])
    with col3:
        st.metric("Avg Score", f"{metrics['average_score']:.1f}%")
    with col4:
        st.metric("Strongest Topic", metrics["strongest_topic"])
    with col5:
        st.metric("Weakest Topic", metrics["weakest_topic"])

    st.subheader("📊 Status Distribution")
    status_df = pd.DataFrame(
        {
            "Status": list(metrics["status_counts"].keys()),
            "Count": list(metrics["status_counts"].values()),
        }
    )
    bar_chart = px.bar(status_df, x="Status", y="Count", color="Status", title="Task Status Overview")
    st.plotly_chart(bar_chart, use_container_width=True)

    st.subheader("📋 Recent Activities")
    tasks = data.get("daily_tasks", [])[-5:]
    if tasks:
        recent_df = pd.DataFrame(tasks)
        st.dataframe(recent_df[["day", "topic", "status", "score", "skill_area"]], use_container_width=True)
    else:
        st.info("No tasks added yet. Go to Daily Activities to add tasks.")

elif page == "👤 Student Profile":
    st.title("👤 Student Profile")
    data = st.session_state.data
    student = data.get("student", {})

    col1, col2 = st.columns(2)
    with col1:
        new_name = st.text_input("Student Name", value=student.get("name", ""), key="student_name")
        new_role = st.text_input("Target Role", value=student.get("target_role", ""), key="student_role")
    with col2:
        total_days = st.number_input("Total Training Days", min_value=1, max_value=90, value=int(student.get("total_days", 30)), key="student_total_days")
        start_date = st.text_input("Start Date", value=student.get("start_date", ""), key="student_start_date")

    skills_text = st.text_area("Skill Areas (comma separated)", value=", ".join(data.get("skills", [])), key="skills_text")

    if st.button("💾 Save Profile", type="primary"):
        is_valid, msg = validate_student_name(new_name)
        if not is_valid:
            st.error(msg)
        else:
            student["name"] = new_name.strip()
            student["target_role"] = new_role.strip()
            student["start_date"] = start_date.strip()
            student["total_days"] = int(total_days)
            data["skills"] = [skill.strip() for skill in skills_text.split(",") if skill.strip()]
            if save_data(data):
                st.session_state.data = data
                st.success("✅ Profile updated successfully!")
                st.rerun()
            else:
                st.error("❌ Failed to save data")

    st.markdown("---")
    st.subheader("📋 Current Profile Information")
    st.write(f"**Name:** {student.get('name', 'N/A')}")
    st.write(f"**Target Role:** {student.get('target_role', 'N/A')}")
    st.write(f"**Start Date:** {student.get('start_date', 'N/A')}")
    st.write(f"**Total Days:** {student.get('total_days', 30)}")
    st.write(f"**Skills:** {', '.join(data.get('skills', []))}")

elif page == "📝 Daily Activities":
    st.title("📝 Daily Activities")
    data = st.session_state.data
    tasks = data.get("daily_tasks", [])

    st.subheader("🔍 Filters")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        filter_status = st.selectbox("Status", ["All", "completed", "in_progress", "pending"])
        filter_score_min = st.number_input("Min Score", min_value=0, max_value=100, value=0)
    
    with col2:
        filter_topic = st.text_input("Topic contains")
        filter_skill = st.text_input("Skill Area")
    
    with col3:
        filter_day = st.number_input("Day", min_value=1, max_value=90, value=1)

    filtered_tasks = filter_tasks(
        data,
        day=filter_day,
        topic=filter_topic,
        status=filter_status,
        skill_area=filter_skill,
        score_min=filter_score_min,
    )
    st.markdown(f"**Showing {len(filtered_tasks)} tasks**")

    with st.expander("➕ Add a new task", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            new_day = st.number_input("Day", min_value=1, max_value=90, value=len(tasks) + 1, key="new_task_day")
            new_topic = st.text_input("Topic", key="new_task_topic")
        with col2:
            new_status = st.selectbox("Status", ["pending", "in_progress", "completed"], key="new_task_status")
            new_score = st.number_input("Score", min_value=0, max_value=100, value=0, key="new_task_score")
        with col3:
            new_task_id = st.text_input("Task ID", key="new_task_id")
            new_skill_area = st.text_input("Skill Area", key="new_task_skill")
        new_remarks = st.text_area("Mentor Remarks", key="new_task_remarks")

        if st.button("Add Task", type="primary"):
            day_valid, day_msg = validate_day(new_day)
            task_id_valid, task_id_msg = validate_task_id(new_task_id, [task.get("task_id", "") for task in tasks])
            status_valid, status_msg = validate_status(new_status)
            score_valid, score_msg = validate_score(new_score)

            if not day_valid:
                st.error(day_msg)
            elif not task_id_valid:
                st.error(task_id_msg)
            elif not status_valid:
                st.error(status_msg)
            elif not score_valid:
                st.error(score_msg)
            else:
                new_task = {
                    "day": int(new_day),
                    "task_id": new_task_id.strip(),
                    "topic": new_topic.strip(),
                    "skill_area": new_skill_area.strip() or "Python",
                    "status": new_status,
                    "score": int(new_score),
                    "mentor_remarks": new_remarks.strip(),
                    "screenshots": [],
                }
                if add_task(data, new_task):
                    st.session_state.data = data
                    st.success("✅ Task added successfully")
                    st.rerun()
                else:
                    st.error("❌ Failed to add task")

    for task in filtered_tasks:
        with st.expander(f"📌 Day {task['day']}: {task['topic']}"):
            col1, col2 = st.columns(2)
            with col1:
                current_status = task.get("status", "pending")
                status_options = ["completed", "in_progress", "pending"]
                new_status = st.selectbox(
                    "Status",
                    status_options,
                    index=status_options.index(current_status) if current_status in status_options else 2,
                    key=f"status_{task['day']}",
                )
                new_score = st.number_input(
                    "Score",
                    min_value=0,
                    max_value=100,
                    value=int(task.get("score", 0)),
                    key=f"score_{task['day']}",
                )
            with col2:
                new_remarks = st.text_area(
                    "Mentor Remarks",
                    value=task.get("mentor_remarks", ""),
                    key=f"remarks_{task['day']}",
                )

            if st.button(f"💾 Save Day {task['day']}", key=f"save_{task['day']}"):
                is_valid, msg = validate_score(new_score)
                if not is_valid:
                    st.error(msg)
                else:
                    updates = {
                        "status": new_status,
                        "score": int(new_score),
                        "mentor_remarks": new_remarks,
                    }
                    if update_task(data, task["day"], updates):
                        st.session_state.data = data
                        st.success(f"✅ Day {task['day']} updated")
                        st.rerun()
                    else:
                        st.error("❌ Failed to update")

    if not tasks:
        st.info("📝 No tasks found. Please add sample data to get started.")

elif page == "📈 Assessment Report":
    st.title("📈 Assessment Report")
    data = st.session_state.data
    metrics = calculate_metrics(data)
    report = generate_readiness_report(data)

    st.code(report, language="text")

    st.markdown("---")
    st.subheader("📤 Export Options")
    col1, col2 = st.columns(2)
    with col1:
        export_json = json.dumps(generate_export_data(data), indent=4)
        st.download_button("Download JSON", data=export_json, file_name="assessment_export.json", mime="application/json")
    with col2:
        export_df = pd.DataFrame(generate_export_data(data))
        csv_data = export_df.to_csv(index=False)
        st.download_button("Download CSV", data=csv_data, file_name="assessment_export.csv", mime="text/csv")

    st.markdown("---")
    st.subheader("⚠️ Mentor Review Mode: Low Score Tasks (< 60%)")
    if metrics["low_score_tasks"]:
        for task in metrics["low_score_tasks"]:
            st.warning(f"📌 Day {task['day']}: {task['topic']} - Score: {task.get('score', 0)}%")
            if task.get("mentor_remarks"):
                st.info(f"📝 Remarks: {task['mentor_remarks']}")
    else:
        st.success("✅ All scored tasks are at or above 60%")