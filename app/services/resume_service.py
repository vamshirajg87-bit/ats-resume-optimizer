"""Business logic for resume analysis.

NOTE: No AI/NLP logic yet — this returns a static placeholder response
so the API contract can be built against before scoring logic exists.
"""

from fastapi import UploadFile

from app.models.schemas import MatchDetails, ResumeAnalysisResponse
from app.utils.file_parser import extract_text
from app.utils.validators import validate_file_size, validate_resume_file


async def analyze_resume(file: UploadFile, job_description: str) -> ResumeAnalysisResponse:
    validate_resume_file(file)

    file_bytes = await file.read()
    validate_file_size(file_bytes)

    # Parsed for future use once scoring logic is implemented; unused for now.
    extract_text(file.filename, file_bytes)

    return ResumeAnalysisResponse(
        filename=file.filename,
        ats_score=0.0,
        match_details=MatchDetails(matched_keywords=[], missing_keywords=[]),
        suggestions=["Analysis logic not yet implemented."],
        status="placeholder",
    )
