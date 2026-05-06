# Automated Resume Screening Tool

A full-stack **Automated Resume Screening Tool** that compares resumes with a job description, extracts important skills, calculates matching scores, identifies missing skills, and ranks candidates automatically.

This project is built using **Python, FastAPI, NLP, Machine Learning, and React**. It is designed as a student-friendly, industry-oriented project for GitHub portfolios.

---

## 📌 Project Overview

Recruiters often receive many resumes for a single job opening. Manually checking each resume is time-consuming and may lead to inconsistent shortlisting.

The **Automated Resume Screening Tool** automates the first-level screening process by analyzing candidate resumes and comparing them with a given job description. It calculates a match score, finds matched and missing skills, and gives a shortlist decision.

---

## 🎯 Objective

The objective of this project is to build a resume screening system that can:

- Process resume text
- Extract skills from resumes
- Compare resumes with job descriptions
- Calculate matching percentage
- Identify missing required skills
- Rank candidates
- Generate screening reports

---

## 🧩 Problem Statement

Manual resume screening becomes difficult when many candidates apply for the same role. HR teams need a faster and more consistent way to shortlist suitable candidates.

This project solves that problem by using Python and NLP techniques to compare resumes with job requirements and automatically rank candidates.

---

## 🚀 Features

- Resume text processing
- Job description matching
- Skill extraction
- Required skills comparison
- Match score calculation
- Matched skills detection
- Missing skills detection
- Candidate ranking
- Shortlist / review / reject decision
- CSV report generation
- FastAPI backend
- React frontend dashboard
- GitHub-ready project structure

---

## 🛠️ Tech Stack

### Backend

- Python
- FastAPI
- Uvicorn
- Pandas
- Scikit-learn
- Regex
- TF-IDF Vectorizer
- Cosine Similarity

### Frontend

- React
- Vite
- JavaScript
- HTML
- CSS
- Axios

### Concepts Used

- Natural Language Processing
- Text Cleaning
- Keyword Matching
- Skill Extraction
- TF-IDF Vectorization
- Cosine Similarity
- Candidate Ranking
- Report Generation

---

## 🔄 Project Workflow

```text
Resume Input
      ↓
Text Cleaning
      ↓
Skill Extraction
      ↓
Job Description Processing
      ↓
Resume and JD Similarity Calculation
      ↓
Required Skills Matching
      ↓
Score Calculation
      ↓
Candidate Ranking
      ↓
Shortlist Decision
      ↓
CSV Report Generation
📁 Project Structure
Automated-Resume-Screening-Tool/
│
├── backend/
│   ├── api/
│   │   └── app.py
│   │
│   ├── src/
│   │   ├── text_cleaner.py
│   │   ├── skill_extractor.py
│   │   ├── resume_matcher.py
│   │   ├── report_generator.py
│   │   └── sample_data.py
│   │
│   ├── data/
│   │   ├── resumes/
│   │   └── job_description.txt
│   │
│   ├── outputs/
│   │   └── screening_report.csv
│   │
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── api.js
│   │   └── styles.css
│   │
│   ├── public/
│   ├── package.json
│   └── README.md
│
├── images/
├── docs/
├── README.md
└── .gitignore
⚙️ Installation and Setup
1. Clone the Repository
git clone https://github.com/your-username/Automated-Resume-Screening-Tool.git
cd Automated-Resume-Screening-Tool
▶️ Backend Setup
1. Go to Backend Folder
cd backend
2. Create Virtual Environment
python -m venv venv
3. Activate Virtual Environment

For Windows:

venv\Scripts\activate

For Mac/Linux:

source venv/bin/activate
4. Install Backend Dependencies
pip install -r requirements.txt
5. Run Backend Server
uvicorn api.app:app --reload

Backend will run at:

http://127.0.0.1:8000

FastAPI Swagger documentation:

http://127.0.0.1:8000/docs
💻 Frontend Setup
1. Go to Frontend Folder
cd frontend
2. Install Frontend Dependencies
npm install
3. Run Frontend
npm run dev

Frontend will run at:

http://localhost:5173
📌 API Endpoints
Method	Endpoint	Description
GET	/	Backend status check
GET	/health	API health check
POST	/screen	Screen a single resume
POST	/screen-batch	Screen multiple resumes
GET	/report	View or download screening report
🧪 Sample Job Description
We are hiring a Python Developer with experience in Python, SQL, Pandas, FastAPI, Machine Learning, APIs, and Data Analysis.
🧪 Sample Resume
Name: Rahul Sharma

Education:
B.Tech in Computer Science

Skills:
Python, SQL, Pandas, NumPy, FastAPI, Data Analysis, Git

Experience:
Worked on backend API development and data analysis dashboards using Python.
📊 Sample Output
Candidate Name: Rahul Sharma
Match Score: 84.50%
Matched Skills: Python, SQL, Pandas, FastAPI, Data Analysis
Missing Skills: Machine Learning
Decision: Shortlisted
✅ Decision Logic
Match Score	Decision
75% and above	Shortlisted
50% to 74%	Needs Manual Review
Below 50%	Rejected
📄 Generated Report

The system generates a CSV report inside:

backend/outputs/screening_report.csv

The report contains:

Candidate name
Resume file name
Match score
Matched skills
Missing skills
Final decision
🖼️ Screenshots

Add your screenshots inside the images/ folder.

![Dashboard](images/dashboard.png)
![Screening Result](images/screening-result.png)
![Swagger API](images/swagger-api.png)

Recommended screenshots:

Project folder structure
Backend running in terminal
FastAPI Swagger UI
Frontend dashboard
Resume screening result
Generated CSV report
GitHub repository preview
🌍 Industry Relevance

Automated resume screening tools are widely used in:

HR departments
Recruitment agencies
Job portals
Campus placement cells
Applicant Tracking Systems
HR tech platforms

This project demonstrates practical skills in:

Python backend development
NLP-based text processing
Machine learning similarity matching
API development
Frontend dashboard design
Data analysis
Report generation
🧠 Learning Outcomes

By building this project, I learned:

How resume screening systems work
How to clean and process text data
How to extract skills from resumes
How to compare resumes with job descriptions
How TF-IDF works
How cosine similarity works
How to create APIs using FastAPI
How to connect React frontend with Python backend
How to generate CSV reports
How to build a GitHub-ready full-stack project
🚀 Future Enhancements
Add PDF resume parsing
Add DOCX resume parsing
Add resume upload from frontend
Add candidate database
Add recruiter login system
Add advanced NLP using spaCy
Add semantic matching using Sentence Transformers
Add downloadable PDF reports
Add email notification for shortlisted candidates
Add fairness and bias-checking module
❓ Interview Questions
1. Explain your project.

This project is an Automated Resume Screening Tool that compares candidate resumes with a job description and ranks candidates based on their skills and text similarity. It extracts skills, calculates match scores, identifies missing skills, and gives a shortlist decision.

2. What problem does this project solve?

It reduces the manual effort required to screen resumes and helps recruiters quickly identify suitable candidates.

3. What technologies did you use?

I used Python, FastAPI, Pandas, Scikit-learn, TF-IDF, cosine similarity, React, Vite, and Axios.

4. What is TF-IDF?

TF-IDF stands for Term Frequency-Inverse Document Frequency. It converts text into numerical features and highlights important words in a document.

5. What is cosine similarity?

Cosine similarity measures how similar two text documents are by comparing their vector representations.

6. How are skills extracted?

Skills are extracted by cleaning resume text and matching it with a predefined list of technical and professional skills.

7. How is the final score calculated?

The final score is calculated using resume-job description similarity and required skill matching.

8. What output does the system generate?

The system generates match score, matched skills, missing skills, candidate ranking, decision status, and CSV report.

9. What challenges did you face?

The main challenges were handling unstructured resume text, cleaning data, matching skills accurately, and creating explainable results.

10. How can this project be improved?

It can be improved by adding PDF/DOCX parsing, semantic NLP models, database storage, authentication, and advanced recruiter analytics.

Prasad Shelar
B.Tech Computer Science Student
⭐ Support

If you found this project useful, give it a star on GitHub.
