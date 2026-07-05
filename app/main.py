from fastapi import FastAPI

from app.core.config import settings
from app.routes import resume

app = FastAPI(title=settings.app_name)

app.include_router(resume.router, prefix=settings.api_v1_prefix)


@app.get("/health", tags=["health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}
