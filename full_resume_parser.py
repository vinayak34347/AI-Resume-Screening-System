
import re
from pypdf import PdfReader

# Step 1: Extract text from PDF
def extract_resume_text(file_path):

    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


# Step 2: Extract candidate information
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

    skills = [
        "Python", "SQL", "Machine Learning",
        "Pandas", "NumPy", "Java", "Power BI"
    ]

    found_skills = []

    for skill in skills:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    return {
        "Name": name.group(1).strip() if name else "Not found",
        "Email": email.group() if email else "Not found",
        "Phone": phone.group() if phone else "Not found",
        "Skills": found_skills
    }


# Step 3: Run the complete system
resume_text = extract_resume_text("sample_resume.pdf")

candidate = extract_details(resume_text)

print("\n===== AI RESUME SCREENING SYSTEM =====")

for key, value in candidate.items():
    print(key, ":", value)
