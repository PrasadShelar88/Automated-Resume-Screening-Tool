from pathlib import Path
import shutil
import uuid
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from .models import ScreeningRequest
from .screener import collect_resume_files, screen_resumes, save_report
from .config import DATA_DIR, RESUME_DIR, OUTPUT_DIR, DEFAULT_REQUIRED_SKILLS

app = FastAPI(title="Automated Resume Screening Tool API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = DATA_DIR / "uploaded_resumes"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
RESUME_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

@app.get("/")
def root():
    return {"message": "Automated Resume Screening Tool API is running", "docs": "/docs"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/default-skills")
def default_skills():
    return {"skills": DEFAULT_REQUIRED_SKILLS}

@app.post("/screen/sample")
def screen_sample(payload: ScreeningRequest):
    required = payload.required_skills or DEFAULT_REQUIRED_SKILLS
    files = collect_resume_files(RESUME_DIR)
    if not files:
        raise HTTPException(status_code=404, detail="No sample resumes found in data/sample_resumes")
    results = screen_resumes(files, payload.job_description, required, payload.threshold)
    report_path = save_report(results)
    return {"total": len(results), "report_path": report_path, "results": results}

@app.post("/screen/upload")
async def screen_uploaded(
    job_title: str = Form("Python Data Analyst"),
    job_description: str = Form(...),
    required_skills: str = Form(""),
    threshold: float = Form(60),
    files: list[UploadFile] = File(...),
):
    run_dir = UPLOAD_DIR / str(uuid.uuid4())
    run_dir.mkdir(parents=True, exist_ok=True)
    saved_paths = []
    for file in files:
        suffix = Path(file.filename).suffix.lower()
        if suffix not in {".txt", ".pdf", ".docx"}:
            raise HTTPException(status_code=400, detail=f"Unsupported file type: {file.filename}")
        dest = run_dir / file.filename
        with dest.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        saved_paths.append(dest)

    required = [s.strip().lower() for s in required_skills.split(",") if s.strip()] or DEFAULT_REQUIRED_SKILLS
    results = screen_resumes(saved_paths, job_description, required, threshold)
    report_path = save_report(results, "uploaded_screening_report.csv")
    return {"job_title": job_title, "total": len(results), "report_path": report_path, "results": results}

@app.get("/report/download")
def download_report(name: str = "screening_report.csv"):
    path = OUTPUT_DIR / name
    if not path.exists():
        raise HTTPException(status_code=404, detail="Report not found. Run screening first.")
    return FileResponse(path, media_type="text/csv", filename=path.name)
