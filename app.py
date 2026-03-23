import streamlit as st
from PyPDF2 import PdfReader

# Page config
st.set_page_config(page_title="Resume Analyzer", page_icon="📄")

# Custom style
st.markdown("""
    <style>
    .main {
        background-color: #f5f7fa;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.title("📄 Smart Resume Analyzer")
st.write("Analyze your resume and get job role suggestions instantly 🚀")

# Upload
uploaded_file = st.file_uploader("📤 Upload your resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    st.success("✅ Resume uploaded successfully!")

    # Read PDF
    pdf_reader = PdfReader(uploaded_file)
    text = ""

    for page in pdf_reader.pages:
        content = page.extract_text()
        if content:
            text += content

    text = text.lower()

    # Skills
    skills_list = [
        "python", "java", "c", "c++", "sql",
        "machine learning", "data science",
        "html", "css", "javascript",
        "react", "node", "excel"
    ]

    found_skills = [skill for skill in skills_list if skill in text]

    st.subheader("🧠 Detected Skills")
    if found_skills:
        st.write(", ".join(found_skills))
    else:
        st.write("No skills detected")

    # Job roles
    job_roles = {
        "Data Scientist": ["python", "machine learning", "data science", "sql"],
        "Web Developer": ["html", "css", "javascript", "react"],
        "Software Developer": ["java", "c", "c++", "python"],
    }

    st.subheader("💼 Job Match Results")

    best_role = None
    best_score = 0
    missing_skills = []

    for role, required_skills in job_roles.items():
        match_count = sum([1 for skill in required_skills if skill in found_skills])
        score = int((match_count / len(required_skills)) * 100)

        st.progress(score / 100)
        st.write(f"{role}: {score}% match")

        if score > best_score:
            best_score = score
            best_role = role
            missing_skills = [s for s in required_skills if s not in found_skills]

    st.subheader("🏆 Best Role")
    st.success(f"{best_role} ({best_score}%)")

    st.subheader("📌 Improve Your Resume")
    if missing_skills:
        for skill in missing_skills:
            st.write("🔹 Add skill:", skill)
    else:
        st.write("🎉 Perfect match!")