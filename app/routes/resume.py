from fastapi import APIRouter, File, Form, UploadFile

from app.services.resume_service import analyze_resume
from app.utils.file_parser import extract_text
from app.utils.validators import validate_file_size, validate_resume_file

router = APIRouter(tags=["resume"])


@router.post("/analyze-resume")
async def analyze_resume_endpoint(
    resume: UploadFile = File(..., description="Resume file (PDF or DOCX)"),
    job_description: str = Form(..., description="Target job description text"),
):
    validate_resume_file(resume)

    file_bytes = await resume.read()
    validate_file_size(file_bytes)

    resume_text = extract_text(resume.filename, file_bytes)

    return analyze_resume(resume_text, job_description)
