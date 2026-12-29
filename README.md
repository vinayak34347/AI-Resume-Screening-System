
# AI Resume Screening and Job Matching System

## Project Overview
A Python-based application that analyzes resumes and compares them with job descriptions using NLP techniques.

## Features
- PDF resume upload
- Candidate information extraction
- Automatic skill detection
- Matched and missing skills
- Skill matching percentage
- TF-IDF and cosine similarity
- Interactive Streamlit dashboard
- Downloadable analysis report

## Technologies Used
- Python
- Streamlit
- Scikit-learn
- PyPDF
- Pandas
- NLP

## Project Structure
```
AI_Resume_Screening_System/
├── app.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Note
The system measures skill overlap and text similarity. It is not intended to make automated hiring decisions.
