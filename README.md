# ATS Resume Optimizer — Backend

FastAPI backend scaffold. No AI/scoring logic yet — `/analyze-resume` returns a placeholder response.

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Docs at http://127.0.0.1:8000/docs

## Endpoint

`POST /api/v1/analyze-resume`

- `resume`: file upload (PDF or DOCX)
- `job_description`: form field (text)

## Project structure

```
app/
  core/      # settings/config
  models/    # pydantic schemas
  routes/    # FastAPI routers
  services/  # business logic
  utils/     # file parsing, validation
```
