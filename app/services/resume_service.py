from app.services.ats_engine import calculate_ats_score


def analyze_resume(resume_text: str, job_description: str):
    return calculate_ats_score(resume_text, job_description)