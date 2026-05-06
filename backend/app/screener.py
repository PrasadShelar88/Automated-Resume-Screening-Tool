from pathlib import Path
from typing import Iterable
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .extractor import read_resume_text, clean_text, extract_email, extract_phone, extract_candidate_name
from .config import SUPPORTED_EXTENSIONS, OUTPUT_DIR

SKILL_ALIASES = {
    "machine learning": ["machine learning", "ml", "classification", "regression"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "power bi": ["power bi", "powerbi"],
    "data analysis": ["data analysis", "eda", "exploratory data analysis"],
    "fastapi": ["fastapi", "api development"],
    "sql": ["sql", "mysql", "postgresql", "sqlite"],
    "javascript": ["javascript", "js"],
}

def normalize_skill(skill: str) -> str:
    return skill.strip().lower()

def skill_present(text: str, skill: str) -> bool:
    text_l = text.lower()
    skill_l = normalize_skill(skill)
    names = SKILL_ALIASES.get(skill_l, [skill_l])
    for name in names:
        pattern = r"(?<![a-z0-9+#.])" + re_escape(name) + r"(?![a-z0-9+#.])"
        if __import__("re").search(pattern, text_l):
            return True
    return False

def re_escape(value: str) -> str:
    return __import__("re").escape(value.lower())

def collect_resume_files(folder: str | Path) -> list[Path]:
    folder = Path(folder)
    if not folder.exists():
        raise FileNotFoundError(f"Resume folder not found: {folder}")
    return sorted([p for p in folder.iterdir() if p.is_file() and p.suffix.lower() in SUPPORTED_EXTENSIONS])

def screen_resumes(resume_paths: Iterable[str | Path], job_description: str, required_skills: list[str], threshold: float = 60) -> list[dict]:
    resume_paths = [Path(p) for p in resume_paths]
    docs = []
    raw_texts = []

    for path in resume_paths:
        raw = read_resume_text(path)
        cleaned = clean_text(raw)
        raw_texts.append(raw)
        docs.append(cleaned)

    if not docs:
        return []

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=5000)
    matrix = vectorizer.fit_transform([job_description] + docs)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    cleaned_jd = clean_text(job_description)
    results = []
    skills = [normalize_skill(s) for s in required_skills if s.strip()]

    for idx, path in enumerate(resume_paths):
        resume_text = docs[idx]
        matched = sorted([s for s in skills if skill_present(resume_text, s)])
        missing = sorted([s for s in skills if s not in matched])
        skill_score = (len(matched) / len(skills) * 100) if skills else 0
        similarity_score = float(similarities[idx] * 100)
        final_score = round((0.65 * similarity_score) + (0.35 * skill_score), 2)
        status = "Shortlisted" if final_score >= threshold else "Needs Review"

        results.append({
            "file_name": path.name,
            "candidate_name": extract_candidate_name(raw_texts[idx], path.name),
            "email": extract_email(raw_texts[idx]),
            "phone": extract_phone(raw_texts[idx]),
            "score": final_score,
            "similarity_score": round(similarity_score, 2),
            "skill_score": round(skill_score, 2),
            "matched_skills": matched,
            "missing_skills": missing,
            "status": status,
        })

    results.sort(key=lambda row: row["score"], reverse=True)
    for rank, row in enumerate(results, start=1):
        row["rank"] = rank
    return results

def save_report(results: list[dict], filename: str = "screening_report.csv") -> str:
    report_path = OUTPUT_DIR / filename
    df = pd.DataFrame(results)
    if not df.empty:
        df["matched_skills"] = df["matched_skills"].apply(lambda x: ", ".join(x))
        df["missing_skills"] = df["missing_skills"].apply(lambda x: ", ".join(x))
    df.to_csv(report_path, index=False)
    return str(report_path)
