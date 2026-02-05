def ats_prompt(resume_text, job_description):
    return f"""
You are a strict ATS system.

Evaluate the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Return ONLY valid JSON.
No explanations.
No markdown.

JSON schema:
{{
  "ats_score": number,
  "keyword_match_percentage": number,
  "missing_keywords": [],
  "formatting_issues": [],
  "improvement_suggestions": []
}}
"""
