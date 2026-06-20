from src.pdf_loader import extract_text_from_pdf
from src.analyser import analyse_resume,analyse_resume_against_jd
from src.logger import logger

logger.info(
    "Extracting text from PDF..."
)

pages=extract_text_from_pdf("Ankit_Kumar_Saini_Resume (3).pdf")

resume_text=""

for page in pages:
    resume_text+=page["text"]+"\n"

job_description = """ Software Development Engineer - 1 (SDE-1)

Responsibilities:
- Design, develop, test, and maintain software applications.
- Write clean, maintainable, and efficient code.
...

Required Skills:
- Strong knowledge of Data Structures and Algorithms.
- Proficiency in Python or Java.
...
"""
summary = analyse_resume(resume_text)

jd_analysis = analyse_resume_against_jd(
    resume_text,
    job_description
)

print(jd_analysis.ats_score)

print(jd_analysis.missing_skills)

print(jd_analysis.suggestions)