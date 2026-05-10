from flask import Flask, render_template, request

from parser import get_resume_text
from cleaner import clean_text
from skills import (
    extract_skills,
    extract_education,
    extract_experience,
    extract_projects
)
from matcher import match_resume

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("dashboard.html")

@app.route("/candidates")
def candidates():
    return render_template("candidates.html")
@app.route("/reports")
def reports():
    return render_template("reports.html")

@app.route("/analyze", methods=["POST"])
def analyze():  

    uploaded_files = request.files.getlist("resumes")

    job_description = request.form["job_description"]

    cleaned_job_description = clean_text(job_description)

    results = []

    for file in uploaded_files:

        raw_text = get_resume_text(file)

        cleaned_text = clean_text(raw_text)

        skills = extract_skills(cleaned_text)
        education = extract_education(cleaned_text)

        experience = extract_experience(cleaned_text)

        projects = extract_projects(cleaned_text)

        result = match_resume(
        cleaned_text,
         cleaned_job_description
   )

        results.append({

    "resume": file.filename,

    "skills": skills,

    "score": result["score"],

    "matched_skills": result["matched_skills"],

    "missing_skills": result["missing_skills"],
    "education": education,
     "experience": experience,
     "projects": projects,

})
    results = sorted(results, key=lambda x: x["score"], reverse=True)

    return render_template("results.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)
