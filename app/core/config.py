from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "ATS Resume Optimizer"
    api_v1_prefix: str = "/api/v1"
    max_upload_size_bytes: int = 5 * 1024 * 1024  # 5 MB
    allowed_content_types: tuple[str, ...] = (
        "application/pdf",
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    )

    class Config:
        env_file = ".env"


settings = Settings()
