import streamlit as st
from PyPDF2 import PdfReader

# =========================
# PAGE TITLE
# =========================

st.title("AI Resume Intelligence System")

# =========================
# FILE UPLOAD
# =========================

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type="pdf"
)

# =========================
# JOB DESCRIPTION INPUT
# =========================

job = st.text_area(
    "Paste Job Description"
)

resume_text = ""

# =========================
# READ PDF FILE
# =========================

if uploaded_file is not None:

    pdf_reader = PdfReader(uploaded_file)

    for page in pdf_reader.pages:

        text = page.extract_text()

        if text:
            resume_text += text.lower()

    st.success("Resume Uploaded Successfully!")

# =========================
# ANALYZE BUTTON
# =========================

if st.button("Analyze"):

    # =========================
    # SKILLS DATABASE
    # =========================

    skills = [
        "python",
        "sql",
        "powerbi",
        "excel",
        "machinelearning",
        "pandas",
        "streamlit",
        "nlp",
        "tableau",
        "communication",
        "java",
        "c++",
        "dataanalytics",
        "statistics",
        "tensorflow",
        "mongodb",
        "mysql",
        "git",
        "github"
    ]

    # =========================
    # JOB DESCRIPTION LOWERCASE
    # =========================

    job_text = job.lower()

    matched = []
    missing = []

    # =========================
    # SKILL MATCHING
    # =========================

    for skill in skills:

        if skill in resume_text and skill in job_text:
            matched.append(skill)

        elif skill in job_text and skill not in resume_text:
            missing.append(skill)

    # =========================
    # SCORE CALCULATION
    # =========================

    total_required = len(matched) + len(missing)

    if total_required > 0:
        score = int((len(matched) / total_required) * 100)

    else:
        score = 0

    # =========================
    # ATS SCORE
    # =========================

    st.subheader("ATS Match Score")

    st.write(f"{score}%")

    # =========================
    # MATCHED SKILLS
    # =========================

    st.subheader("Matched Skills")

    if matched:
        st.write(matched)

    else:
        st.write("No matched skills found.")

    # =========================
    # MISSING SKILLS
    # =========================

    st.subheader("Missing Skills")

    if missing:
        st.write(missing)

    else:
        st.write("No missing skills.")

    # =========================
    # AI SUGGESTIONS
    # =========================

    st.subheader("AI Suggestions")

    if len(missing) > 0:

        for skill in missing:

            st.write(
                f"👉 Consider learning {skill} to improve your ATS score."
            )

    else:

        st.success(
            "Excellent! Your resume matches the job requirements well."
        )

    # =========================
    # FINAL RESULT MESSAGE
    # =========================

    if score >= 80:

        st.success(
            "Strong Resume Match for this Job Role!"
        )

    elif score >= 50:

        st.warning(
            "Good Match, but improvement is needed."
        )

    else:

        st.error(
            "Low ATS Match Score. Improve missing skills."
        )

