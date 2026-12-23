import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Student Task Tracker",
    page_icon="📚",
    layout="wide"
)

# Initialize tasks
if "tasks" not in st.session_state:
    st.session_state.tasks = []

if "task_id" not in st.session_state:
    st.session_state.task_id = 1

# Sidebar
st.sidebar.title("📚 Student Tracker")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "All Tasks", "Pending", "Completed"]
)

# Main heading
st.title("🎓 Student Task Tracker")
st.write("Manage your daily academic activities.")

# Dashboard statistics
tasks = st.session_state.tasks

total = len(tasks)
completed = sum(1 for t in tasks if t["status"] == "Completed")
pending = total - completed

col1, col2, col3 = st.columns(3)

col1.metric("Total Tasks", total)
col2.metric("Pending Tasks", pending)
col3.metric("Completed Tasks", completed)

st.divider()

# Add Task
st.subheader("➕ Add New Task")

with st.form("task_form"):

    name = st.text_input("Task Name")

    col1, col2 = st.columns(2)

    with col1:
        priority = st.selectbox(
            "Priority",
            ["High", "Medium", "Low"]
        )

    with col2:
        due_date = st.date_input("Due Date")

    submit = st.form_submit_button("Add Task")

    if submit:

        if name.strip():

            task = {
                "id": st.session_state.task_id,
                "name": name,
                "priority": priority,
                "due_date": due_date,
                "status": "Pending"
            }

            st.session_state.tasks.append(task)
            st.session_state.task_id += 1

            st.success("Task added successfully!")
            st.rerun()

        else:
            st.warning("Please enter a task name.")

st.divider()

# Search
st.subheader("🔍 Search Tasks")

search = st.text_input("Search by task name")

# Display tasks
st.subheader("📋 Task List")

if page == "Pending":
    display_tasks = [t for t in tasks if t["status"] == "Pending"]

elif page == "Completed":
    display_tasks = [t for t in tasks if t["status"] == "Completed"]

else:
    display_tasks = tasks

if search:
    display_tasks = [
        t for t in display_tasks
        if search.lower() in t["name"].lower()
    ]

if not display_tasks:
    st.info("No tasks found.")

else:

    for task in display_tasks:

        with st.container(border=True):

            col1, col2, col3 = st.columns([3, 2, 2])

            with col1:
                st.write(f"### {task['name']}")
                st.write(f"Task ID: {task['id']}")

            with col2:
                st.write(f"Priority: {task['priority']}")
                st.write(f"Due Date: {task['due_date']}")

            with col3:
                st.write(f"Status: {task['status']}")

                if task["status"] == "Pending":

                    if st.button("Mark Complete", key=f"complete_{task['id']}"):
                        task["status"] = "Completed"
                        st.rerun()

                if st.button("Delete", key=f"delete_{task['id']}"):
                    st.session_state.tasks.remove(task)
                    st.rerun()