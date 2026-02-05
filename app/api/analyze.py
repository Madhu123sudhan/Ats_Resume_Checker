from fastapi import APIRouter, UploadFile, File
import shutil, uuid
from app.services.parser import extract_text
from app.services.llm import analyze_resume_llm

router = APIRouter()


@router.post("/analyze")
async def analyze_resume(resume: UploadFile = File(...), jd: str = ""):
    # ✅ Determine extension SAFELY
    if resume.content_type == "application/pdf":
        ext = ".pdf"
    elif resume.content_type in [
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ]:
        ext = ".docx"
    else:
        return {"error": f"Unsupported file type: {resume.content_type}"}

    temp_filename = f"temp_{uuid.uuid4()}{ext}"

    with open(temp_filename, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    resume_text = extract_text(temp_filename)

    result = analyze_resume_llm(resume_text, jd)

    return {"result": result}
