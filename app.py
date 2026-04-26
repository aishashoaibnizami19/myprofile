
import streamlit as st
from datetime import date

st.set_page_config(page_title="Aisha Profile", page_icon="👩‍💻", layout="wide")

# Calculate dynamic age
birth_date = date(2016, 9, 26)
today = date.today()
age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))

# Header
st.title("My Profile")
st.subheader("Student | Future Tech Explorer")

# Profile Section
col1, col2 = st.columns([1, 3])




st.markdown("## Aisha")
st.markdown(f"**Age:** {age} years")
st.markdown("🎓 Student")
st.markdown("📍 Karachi, Pakistan")
st.markdown(
    "I am currently learning English, Mathematics, and Information Technology."
)

# Skills Section
st.markdown("---")
st.subheader("Skills")

skills = [
    "English", "Mathematics", "Basic Computer Skills", "Typing", "Internet Basics"
]

st.write(", ".join(skills))

# Projects Section
st.markdown("---")
st.subheader("Featured Projects")

projects = {
    "English Learning": "Practicing reading, writing, and vocabulary every day.",
    "Math Practice": "Learning numbers, addition, subtraction, and problem-solving.",
    "Computer Basics": "Exploring typing, drawing, and using educational software."
}

for project, description in projects.items():
    with st.expander(project):
        st.write(description)

# Footer
st.markdown("---")
st.success("Thanks for visiting my profile!")
