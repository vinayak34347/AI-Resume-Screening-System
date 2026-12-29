
from pypdf import PdfReader
from pathlib import Path

def extract_resume_text(file_path):

    if not Path(file_path).exists():
        print("Error: Resume PDF not found!")
        return None

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text


resume_text = extract_resume_text("sample_resume.pdf")

if resume_text:
    print("===== EXTRACTED RESUME TEXT =====")
    print(resume_text)
