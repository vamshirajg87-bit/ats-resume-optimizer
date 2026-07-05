import re
import string
from typing import Dict, List


SKILL_SET = {
    "python", "sql", "java", "scala", "aws", "azure", "gcp",
    "snowflake", "databricks", "spark", "pyspark", "kafka",
    "airflow", "docker", "kubernetes", "terraform", "dbt",
    "git", "power bi", "tableau"
}

SECTIONS = ["summary", "skills", "experience", "education", "projects", "certifications"]


def normalize(text: str) -> str:
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text


def keyword_score(resume: str, job: str):
    resume_tokens = set(normalize(resume).split())
    job_tokens = set(normalize(job).split())

    matched = list(resume_tokens.intersection(job_tokens))
    missing = list(job_tokens - resume_tokens)

    score = min(40, int((len(matched) / (len(job_tokens) + 1)) * 40))

    return matched, missing, score


def skill_score(resume: str):
    text = normalize(resume)

    detected = []
    missing = []

    for skill in SKILL_SET:
        if skill in text:
            detected.append(skill)
        else:
            missing.append(skill)

    score = int((len(detected) / len(SKILL_SET)) * 25)

    return detected, missing, score


def experience_score(resume: str, job: str):
    pattern = r"(\d+)\+?\s*(years|yrs|year)"

    resume_years = re.findall(pattern, resume.lower())
    job_years = re.findall(pattern, job.lower())

    resume_exp = max([int(x[0]) for x in resume_years], default=0)
    job_exp = max([int(x[0]) for x in job_years], default=0)

    if resume_exp >= job_exp:
        score = 20
    else:
        score = max(0, 20 - (job_exp - resume_exp) * 5)

    return resume_exp, job_exp, score


def completeness_score(resume: str):
    text = resume.lower()

    missing = []
    found = 0

    for section in SECTIONS:
        if section not in text:
            missing.append(section)
        else:
            found += 1

    score = int((found / len(SECTIONS)) * 15)

    return missing, score


def calculate_ats_score(resume: str, job: str) -> Dict:

    matched_keywords, missing_keywords, k_score = keyword_score(resume, job)
    detected_skills, missing_skills, s_score = skill_score(resume)
    resume_exp, job_exp, e_score = experience_score(resume, job)
    missing_sections, c_score = completeness_score(resume)

    total = k_score + s_score + e_score + c_score

    return {
        "ats_score": total,
        "breakdown": {
            "keyword_score": k_score,
            "skills_score": s_score,
            "experience_score": e_score,
            "completeness_score": c_score
        },
        "matched_keywords": matched_keywords[:20],
        "missing_keywords": missing_keywords[:20],
        "detected_skills": detected_skills,
        "missing_skills": missing_skills,
        "missing_sections": missing_sections,
        "experience": {
            "resume_years": resume_exp,
            "required_years": job_exp
        }
    }
