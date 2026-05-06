# Automated Resume Screening Tool - Backend

FastAPI backend for screening resumes using text extraction, TF-IDF similarity, required-skill matching, ranking, shortlist decisions, and CSV report generation.

## Features

- Upload TXT, PDF, and DOCX resumes
- Screen built-in sample resumes
- Clean resume text
- Extract candidate name, email, and phone
- Match required skills
- Calculate TF-IDF cosine similarity
- Generate final score and shortlist status
- Export CSV report
- FastAPI Swagger docs

## Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

For Mac/Linux:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

## Run API

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Run CLI Demo

```bash
python run.py
```

## Important Endpoints

- `GET /health`
- `GET /default-skills`
- `POST /screen/sample`
- `POST /screen/upload`
- `GET /report/download`
