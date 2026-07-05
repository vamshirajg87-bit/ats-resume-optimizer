from pydantic import BaseModel, Field


class ResumeAnalysisRequest(BaseModel):
    """Metadata accompanying the uploaded resume file (job description text)."""

    job_description: str = Field(..., min_length=1, description="Target job description text")


class MatchDetails(BaseModel):
    matched_keywords: list[str] = Field(default_factory=list)
    missing_keywords: list[str] = Field(default_factory=list)


class ResumeAnalysisResponse(BaseModel):
    filename: str
    ats_score: float = Field(..., ge=0, le=100, description="Placeholder ATS compatibility score")
    match_details: MatchDetails
    suggestions: list[str] = Field(default_factory=list)
    status: str = "success"
