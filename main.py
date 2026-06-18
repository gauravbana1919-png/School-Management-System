import streamlit as st
import json
from pathlib import Path

# ---------------- DATABASE ----------------

DATABASE = "school_data.json"

data = {
    "student": [],
    "Teacher": []
}

if Path(DATABASE).exists():
    with open(DATABASE, "r") as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(DATABASE, "w") as f:
        json.dump(data, f, indent=4)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="School Management System",
    page_icon="🎓",
    layout="wide"
)

# ---------------- CSS ----------------

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg,#0f172a,#1e293b,#111827);
}

.main-title {
    text-align:center;
    color:white;
    font-size:55px;
    font-weight:bold;
}

.card {
    background: rgba(255,255,255,0.08);
    border-radius:20px;
    padding:25px;
    text-align:center;
    color:white;
    border:1px solid rgba(255,255,255,0.1);
}

</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.markdown(
    "<h1 class='main-title'>🎓 School Management System</h1>",
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------

menu = st.sidebar.selectbox(
    "Navigation",
    [
        "Dashboard",
        "Students",
        "Teachers",
        "Grades"
    ]
)

# ---------------- DASHBOARD ----------------

if menu == "Dashboard":

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            label="👨‍🎓 Total Students",
            value=len(data["student"])
        )

    with col2:
        st.metric(
            label="👨‍🏫 Total Teachers",
            value=len(data["Teacher"])
        )

    st.success("Welcome to School Management System 🚀")

# ---------------- STUDENTS ----------------

elif menu == "Students":

    st.header("👨‍🎓 Student Registration")

    with st.form("student_form"):

        name = st.text_input("Student Name")
        age = st.number_input("Age", min_value=1)
        roll_no = st.number_input("Roll Number", min_value=1)
        email = st.text_input("Email")

        submit = st.form_submit_button("Register Student")

        if submit:

            for s in data["student"]:
                if s["roll no "] == roll_no:
                    st.error("Student already exists!")
                    st.stop()

            data["student"].append({
                "name": name,
                "age": age,
                "roll no ": roll_no,
                "email ": email,
                "grades": {}
            })

            save()

            st.success(f"{name} Registered Successfully")

    st.subheader("📋 Registered Students")

    if data["student"]:
        st.json(data["student"])
    else:
        st.info("No students registered.")

# ---------------- TEACHERS ----------------

elif menu == "Teachers":

    st.header("👨‍🏫 Teacher Registration")

    with st.form("teacher_form"):

        name = st.text_input("Teacher Name")
        subject = st.text_input("Subject")
        salary = st.number_input("Salary", min_value=0)

        submit = st.form_submit_button("Register Teacher")

        if submit:

            data["Teacher"].append({
                "name": name,
                "subject": subject,
                "salary": salary
            })

            save()

            st.success(f"{name} Registered Successfully")

    st.subheader("📋 Registered Teachers")

    if data["Teacher"]:
        st.json(data["Teacher"])
    else:
        st.info("No teachers registered.")

# ---------------- GRADES ----------------

elif menu == "Grades":

    st.header("📚 Add Student Grades")

    roll_no = st.number_input("Roll Number", min_value=1)

    subject = st.text_input("Subject")

    marks = st.number_input(
        "Marks",
        min_value=0.0,
        max_value=100.0
    )

    if st.button("Save Grade"):

        found = False

        for s in data["student"]:

            if s["roll no "] == roll_no:

                s["grades"][subject] = marks

                save()

                st.success("Grade Added Successfully")

                found = True

                break

        if not found:
            st.error("Student not found!")

    st.subheader("📋 Students With Grades")

    if data["student"]:
        st.json(data["student"])
