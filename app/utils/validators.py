"""Request validation helpers for resume uploads."""

from fastapi import HTTPException, UploadFile, status

from app.core.config import settings

ALLOWED_EXTENSIONS = (".pdf", ".docx")

# Some HTTP clients don't set a specific MIME type for .docx uploads and fall
# back to this generic value. Extension is the authoritative check; this set
# is only used to reject content-types that are clearly wrong (e.g. images).
_GENERIC_FALLBACK_CONTENT_TYPES = ("application/octet-stream",)


def validate_resume_file(file: UploadFile) -> None:
    if not file.filename or not file.filename.lower().endswith(ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported file type. Allowed extensions: {', '.join(ALLOWED_EXTENSIONS)}",
        )

    allowed_content_types = settings.allowed_content_types + _GENERIC_FALLBACK_CONTENT_TYPES
    if file.content_type not in allowed_content_types:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported content type: {file.content_type}",
        )


def validate_file_size(file_bytes: bytes) -> None:
    if len(file_bytes) == 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Uploaded file is empty.",
        )

    if len(file_bytes) > settings.max_upload_size_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=f"File exceeds maximum allowed size of {settings.max_upload_size_bytes} bytes.",
        )
