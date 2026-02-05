from fastapi import FastAPI
from app.api.analyze import router

app = FastAPI(title="ATS Resume Checker")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "ATS API running"}
