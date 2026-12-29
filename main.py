
import re
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. Extract resume text
def extract_resume_text(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# 2. Extract candidate details
def extract_details(text):
    email = re.search(
        r'[\w.+-]+@[\w-]+\.[\w.-]+',
        text
    )

    phone = re.search(
        r'\b\d{10}\b',
        text
    )

    name = re.search(
        r'Name:\s*(.+)',
        text
    )

    return {
        "Name": name.group(1).strip() if name else "Not found",
        "Email": email.group() if email else "Not found",
        "Phone": phone.group() if phone else "Not found"
    }


# 3. Extract skills
def extract_skills(text):
    skills = [
        "Python", "SQL", "Machine Learning",
        "Pandas", "NumPy", "Java",
        "Power BI", "Deep Learning"
    ]

    found = []

    for skill in skills:
        pattern = r'(?<!\w)' + re.escape(skill) + r'(?!\w)'

        if re.search(pattern, text, re.IGNORECASE):
            found.append(skill)

    return found


# 4. Match resume skills with job skills
def match_skills(resume_skills, job_skills):
    matched = [
        skill for skill in job_skills
        if skill.lower() in [s.lower() for s in resume_skills]
    ]

    missing = [
        skill for skill in job_skills
        if skill.lower() not in [s.lower() for s in matched]
    ]

    score = (
        len(matched) / len(job_skills) * 100
        if job_skills else 0
    )

    return matched, missing, score


# 5. Calculate text similarity
def calculate_similarity(resume_text, job_description):
    vectorizer = TfidfVectorizer()

    matrix = vectorizer.fit_transform([
        resume_text,
        job_description
    ])

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )

    return similarity[0][0] * 100


# 6. Main program
try:
    resume_text = extract_resume_text("sample_resume.pdf")

    job_description = """
    We are looking for a Python developer
    with SQL, Machine Learning, Pandas,
    Deep Learning and Power BI skills.
    """

    candidate = extract_details(resume_text)
    resume_skills = extract_skills(resume_text)

    job_skills = [
        "Python", "SQL", "Machine Learning",
        "Pandas", "Deep Learning", "Power BI"
    ]

    matched, missing, skill_score = match_skills(
        resume_skills, job_skills
    )

    similarity_score = calculate_similarity(
        resume_text, job_description
    )

    print("\n===== AI RESUME SCREENING SYSTEM =====")

    print("\nCANDIDATE DETAILS")
    for key, value in candidate.items():
        print(key, ":", value)

    print("\nRESUME SKILLS:", resume_skills)
    print("MATCHED SKILLS:", matched)
    print("MISSING SKILLS:", missing)

    print("\nSKILL MATCH SCORE:", round(skill_score, 2), "%")
    print("TEXT SIMILARITY SCORE:", round(similarity_score, 2), "%")

except FileNotFoundError:
    print("Error: sample_resume.pdf not found.")

except Exception as e:
    print("Error:", e)
