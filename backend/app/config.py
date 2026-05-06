from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RESUME_DIR = DATA_DIR / "sample_resumes"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

SUPPORTED_EXTENSIONS = {".txt", ".pdf", ".docx"}

DEFAULT_REQUIRED_SKILLS = [
    "python", "sql", "pandas", "numpy", "scikit-learn", "machine learning",
    "data analysis", "excel", "power bi", "fastapi", "git"
]
