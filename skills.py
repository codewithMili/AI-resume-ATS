def extract_skills(text):
    text = text.lower()
    
    skills_list = [
    "python",
    "java",
    "c++",
    "sql",
    "react",
    "nodejs",
    "python",
"python3",
"react",
"reactjs",
"react js",
"nodejs",
"node js",
"express",
"mysql",
"postgresql",
"firebase",
"pytorch",
"scikit learn",
"scikit-learn",
"opencv",
"tailwind",
"typescript",
"nextjs",
"next js",
    "mongodb",
    "html",
    "css",
    "javascript",
    "docker",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pandas",
    "numpy",
    "c",
"csharp",
".net",
"spring boot",
"kubernetes",
"jenkins",
"redis",
"graphql",
"rest api",
"power bi",
"excel",
"tableau",
"data analysis",
"nlp",
"computer vision",
"fastapi",
"streamlit",
"mongodb",
"sqlite",
"oracle",
"figma",
"github",
"oop",
"dsa",
    "flask",
    "django",
    "aws",
    "git",
    "linux",
]
    

    found_skills = []

    for skill in skills_list:

       if f" {skill} " in f" {text} ":
            found_skills.append(skill)

    found_skills = list(set(found_skills))

    return found_skills

import re

def extract_education(text):
    education_keywords = [
        "btech", "b.e", "mtech", "mba",
        "bachelor", "master", "phd",
        "computer science", "engineering"
    ]

    found = []

    for edu in education_keywords:
        if edu.lower() in text.lower():
            found.append(edu)

    return list(set(found))


def extract_experience(text):
    pattern = r'(\d+)\+?\s+years?'

    matches = re.findall(pattern, text.lower())

    if matches:
        return max(matches)

    return "0"


def extract_projects(text):
    project_keywords = [
        "project", "portfolio", "developed",
        "built", "created", "designed"
    ]

    found = []

    for word in project_keywords:
        if word.lower() in text.lower():
            found.append(word)

    return list(set(found))
