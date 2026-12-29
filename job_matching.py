
# Candidate skills
resume_skills = [
    "Python",
    "SQL",
    "Pandas",
    "Machine Learning"
]

# Job requirements
job_skills = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Power BI"
]

# Find matching skills
matched_skills = []

for skill in job_skills:
    if skill.lower() in [s.lower() for s in resume_skills]:
        matched_skills.append(skill)

# Find missing skills
missing_skills = []

for skill in job_skills:
    if skill not in matched_skills:
        missing_skills.append(skill)

# Calculate matching percentage
score = (len(matched_skills) / len(job_skills)) * 100

print("===== JOB MATCHING RESULTS =====")

print("Matched Skills:", matched_skills)
print("Missing Skills:", missing_skills)

print("Job Matching Score:", round(score, 2), "%")
