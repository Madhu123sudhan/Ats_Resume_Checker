import os, json
from dotenv import load_dotenv
from groq import Groq
from app.utils.prompts import ats_prompt

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_resume_llm(resume_text: str, jd_text: str) -> dict:
    prompt = ats_prompt(resume_text, jd_text)

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # 🔥 Groq-supported
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.1
    )

    raw_output = response.choices[0].message.content

    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {
            "error": "LLM returned invalid JSON",
            "raw_output": raw_output
        }
