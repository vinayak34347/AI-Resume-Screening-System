
import re

resume_text = """
Name: Rahul Moody
Email: rahulmoody@gmail.com
Phone: 9123456789
Skills: Python, SQL, Machine Learning, Pandas,JAva, Power BI
"""

# Extract email
email = re.search(
    r'[\w.+-]+@[\w-]+\.[\w.-]+',
    resume_text
)

# Extract phone number
phone = re.search(
    r'\b\d{10}\b',
    resume_text
)

# Extract name
name = re.search(
    r'Name:\s*(.+)',
    resume_text
)

# Extract skills
skills_list = [
    "Python",
    "SQL",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Java",
    "Power BI"
]

found_skills = []

for skill in skills_list:
    if skill.lower() in resume_text.lower():
        found_skills.append(skill)

print("===== CANDIDATE DETAILS =====")

print("Name:", name.group(1) if name else "Not found")
print("Email:", email.group() if email else "Not found")
print("Phone:", phone.group() if phone else "Not found")
print("Skills:", found_skills)
