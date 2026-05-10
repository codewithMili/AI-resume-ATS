from parser import get_resume_text
from cleaner import clean_text
from skills import extract_skills
from matcher import match_resume
from ner import extract_email, extract_phone

import os

job_description = """
Looking for a Python developer with React,
SQL, Docker, and Machine Learning skills.
"""

cleaned_job_description = clean_text(job_description)

results = []

resume_folder = "resumes"

for file_name in os.listdir(resume_folder):

    if file_name.endswith(".pdf"):

        resume_path = os.path.join(resume_folder, file_name)

        raw_text = get_resume_text(resume_path)

        cleaned_text = clean_text(raw_text)

        skills = extract_skills(cleaned_text)
        print(cleaned_text[:1000])
        
        email = extract_email(raw_text)

        phone = extract_phone(raw_text)

        match_score = match_resume(
            cleaned_text,
            cleaned_job_description
        )

        results.append({
            "resume": file_name,
            "email": email,
            "phone": phone,
            "skills": skills,
            "score": match_score
        })

results = sorted(
    results,
    key=lambda x: x["score"],
    reverse=True
)

print("\n===== Candidate Rankings =====\n")

for candidate in results:

    print("Resume:", candidate["resume"])

    print("Email:", candidate["email"])

    print("Phone:", candidate["phone"])

    print("Skills:", candidate["skills"])

    print(f"Match Score: {candidate['score']:.2f}%")

    print("-" * 40)