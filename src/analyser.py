# this will provide the summary
from src.llm import get_llm
from src.prompts import resume_summary_prompt, resume_jd_prompt
from src.model import ResumeAnalysis ,ResumeJDAnalysis

from src.llm import get_llm


def invoke_chain( prompt,output_model,input_data):

    llm = get_llm()

    structured_llm = llm.with_structured_output(
        output_model
    )

    chain = prompt | structured_llm

    response = chain.invoke(input_data)

    return response

def analyse_resume(resume_text):

    return invoke_chain(
        prompt=resume_summary_prompt,
        output_model=ResumeAnalysis,
        input_data={
            "resume_text": resume_text
        }
    )

def analyse_resume_against_jd(resume_text,job_description):

    return invoke_chain(
        prompt=resume_jd_prompt,
        output_model=ResumeJDAnalysis,
        input_data={
            "resume_text": resume_text,
            "job_description": job_description
        }
    )