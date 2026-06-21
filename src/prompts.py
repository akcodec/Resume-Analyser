from langchain_core.prompts import PromptTemplate
from src.model import ResumeAnalysis

resume_summary_prompt=PromptTemplate(
    input_variables=["resume_text"],
    template="""

You are an expert resume analyzer.

Analyze the following resume and provide a concise professional summary.

Resume:
{resume_text}

Instrucions:
-summarize the candidate's profile.
-Highlight key skills and experience.
-keep the response professional and consise.
"""
)

#we required prompt for finding ats score 

resume_jd_prompt = PromptTemplate(
    input_variables=["resume_text", "job_description"],
    template="""
You are an ATS expert.

Compare the following resume with the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Instructions:

- Generate an ATS score between 0 and 100.
- Identify missing skills.
- Identify strengths.
- Give suggestions for improving the resume.

Return concise responses.
"""
)