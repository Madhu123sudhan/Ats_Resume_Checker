# ats-resume-checker
ATS Resume Checker using LLM (GROQ)

# ATS Resume Checker

FastAPI-based ATS resume analysis tool using LLMs (SambaNova).

## Features
- Resume vs Job Description analysis
- ATS score and feedback
- LLM-powered insights

## Tech Stack
- FastAPI
- OpenAI SDK (SambaNova-compatible)
- Python

## Setup
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
