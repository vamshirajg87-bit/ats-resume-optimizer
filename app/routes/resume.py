from fastapi import APIRouter, File, Form, UploadFile

from app.models.schemas import ResumeAnalysisResponse
from app.services.resume_service import analyze_resume

router = APIRouter(tags=["resume"])


@router.post("/analyze-resume", response_model=ResumeAnalysisResponse)
async def analyze_resume_endpoint(
    resume: UploadFile = File(..., description="Resume file (PDF or DOCX)"),
    job_description: str = Form(..., description="Target job description text"),
) -> ResumeAnalysisResponse:
    return await analyze_resume(resume, job_description)
