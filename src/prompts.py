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