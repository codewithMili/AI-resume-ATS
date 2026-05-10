from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def match_resume(resume_text, job_description):

    documents = [resume_text, job_description]

    tfidf = TfidfVectorizer()

    tfidf_matrix = tfidf.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0] * 100

    skills_list = [
    "python", "java", "c", "c++", "sql",
    "react", "nodejs", "mongodb", "mysql",
    "html", "css", "javascript", "docker",
    "linux", "aws", "django", "flask"
]
    resume_words = set(resume_text.split())
    jd_words = set(job_description.split())

    resume_skills = [skill for skill in skills_list if skill in resume_words]
    jd_skills = [skill for skill in skills_list if skill in jd_words]

    matched_skills = list(set(resume_skills).intersection(jd_skills))

    missing_skills = list(set(jd_skills) - set(resume_skills))
    skill_match_percentage = (len(matched_skills) / len(jd_skills)) * 100 if jd_skills else 0
    tfidf_score = similarity

    final_score = (
    skill_match_percentage * 0.7
    + tfidf_score * 0.3
)

    return{
            "score": round(final_score, 2),
            "matched_skills": matched_skills[:10],
            "missing_skills": missing_skills[:10]
        }