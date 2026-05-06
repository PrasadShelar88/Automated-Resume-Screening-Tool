from app.screener import collect_resume_files, screen_resumes, save_report
from app.config import RESUME_DIR, DEFAULT_REQUIRED_SKILLS

JOB_DESCRIPTION = """
We are hiring a Python Data Analyst with strong Python, SQL, Pandas, NumPy, Excel, Power BI,
data analysis, machine learning basics, scikit-learn, FastAPI and Git knowledge.
"""

if __name__ == "__main__":
    files = collect_resume_files(RESUME_DIR)
    results = screen_resumes(files, JOB_DESCRIPTION, DEFAULT_REQUIRED_SKILLS, threshold=60)
    report = save_report(results)
    print("\nAutomated Resume Screening Results")
    print("-" * 45)
    for row in results:
        print(f"#{row['rank']} {row['candidate_name']} | Score: {row['score']} | {row['status']}")
        print(f"   Matched: {', '.join(row['matched_skills'])}")
        print(f"   Missing: {', '.join(row['missing_skills'])}\n")
    print(f"CSV report saved at: {report}")
