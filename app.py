
import streamlit as st
import re
import pandas as pd
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
h1 {
    color: #17365D;
}
.stButton button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    height: 45px;
    width: 100%;
}
</style>
""", unsafe_allow_html=True)

# HEADER
st.title("📄 AI Resume Screening System")
st.caption("Intelligent Resume Analysis and Job Matching Platform")

st.divider()

# SIDEBAR
st.sidebar.title("Navigation")
st.sidebar.info("AI Resume Screening System")
st.sidebar.write("Upload a resume and compare it with a job description.")

# INPUT SECTION
col1, col2 = st.columns(2)

with col1:
    st.subheader("📁 Upload Resume")

    uploaded_file = st.file_uploader(
        "Upload PDF Resume",
        type=["pdf"]
    )

with col2:
    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste Job Description",
        height=180
    )

# ANALYZE BUTTON
if st.button("🚀 Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        try:
            # PDF EXTRACTION
            reader = PdfReader(uploaded_file)
            resume_text = ""

            for page in reader.pages:
                resume_text += page.extract_text() or ""

            if not resume_text.strip():
                st.error("No readable text found in PDF.")
                st.stop()

            # CANDIDATE DETAILS
            email = re.search(
                r'[\w.+-]+@[\w-]+\.[\w.-]+',
                resume_text
            )

            phone = re.search(
                r'\b\d{10}\b',
                resume_text
            )

            name = re.search(
                r'Name:\s*(.+)',
                resume_text,
                re.IGNORECASE
            )

            # SKILL EXTRACTION
            skills = [
                "Python", "SQL", "Machine Learning",
                "Pandas", "NumPy", "Java",
                "Power BI", "Deep Learning"
            ]

            def find_skills(text):
                found = []

                for skill in skills:
                    pattern = (
                        r'(?<!\w)' +
                        re.escape(skill) +
                        r'(?!\w)'
                    )

                    if re.search(pattern, text, re.IGNORECASE):
                        found.append(skill)

                return found

            resume_skills = find_skills(resume_text)
            job_skills = find_skills(job_description)

            matched = [
                skill for skill in job_skills
                if skill in resume_skills
            ]

            missing = [
                skill for skill in job_skills
                if skill not in resume_skills
            ]

            score = (
                len(matched) / len(job_skills) * 100
                if job_skills else 0
            )

            # TEXT SIMILARITY
            if not job_description.strip():
                similarity_score = 0
            else:
                vectorizer = TfidfVectorizer()

                matrix = vectorizer.fit_transform([
                    resume_text,
                    job_description
                ])

                similarity_score = (
                    cosine_similarity(
                        matrix[0:1],
                        matrix[1:2]
                    )[0][0] * 100
                )

            # RESULTS
            st.divider()
            st.header("📊 Analysis Dashboard")

            # METRICS
            c1, c2, c3 = st.columns(3)

            c1.metric("Skill Match", f"{score:.2f}%")
            c2.metric("Text Similarity", f"{similarity_score:.2f}%")
            c3.metric("Matched Skills", len(matched))

            # PROGRESS BAR
            st.subheader("Skill Matching Progress")
            st.progress(int(score))

            # CANDIDATE DETAILS
            st.subheader("👤 Candidate Information")

            st.write(
                "**Name:**",
                name.group(1).strip() if name else "Not found"
            )

            st.write(
                "**Email:**",
                email.group() if email else "Not found"
            )

            st.write(
                "**Phone:**",
                phone.group() if phone else "Not found"
            )

            # SKILL RESULTS
            left, right = st.columns(2)

            with left:
                st.subheader("✅ Matched Skills")

                if matched:
                    for skill in matched:
                        st.success(skill)
                else:
                    st.info("No matching skills found.")

            with right:
                st.subheader("❌ Missing Skills")

                if missing:
                    for skill in missing:
                        st.warning(skill)
                else:
                    st.success("No missing skills.")

            # DOWNLOAD REPORT
            report = f"""
AI RESUME SCREENING REPORT

Candidate Name:
{name.group(1).strip() if name else 'Not found'}

Email:
{email.group() if email else 'Not found'}

Phone:
{phone.group() if phone else 'Not found'}

Matched Skills:
{', '.join(matched)}

Missing Skills:
{', '.join(missing)}

Skill Match:
{score:.2f}%

Text Similarity:
{similarity_score:.2f}%

Note: Scores represent skill overlap and text similarity,
not overall candidate suitability.
"""

            st.divider()

            st.download_button(
                label="📥 Download Analysis Report",
                data=report,
                file_name="resume_analysis_report.txt",
                mime="text/plain"
            )

            st.info(
                "This tool supports resume analysis. "
                "It should not make hiring decisions automatically."
            )

        except Exception as e:
            st.error(f"Something went wrong: {e}")
