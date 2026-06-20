# this will provide the summary
from src.llm import get_llm
from src.prompts import resume_summary_prompt
from src.model import ResumeAnalysis

def analyse_resume(resume_text):

    llm=get_llm()
    # now we add pydantic class resumeAnalysis so that ouput we receive in a fixed format
    structured_llm=llm.with_structured_output(ResumeAnalysis)
    chain=resume_summary_prompt|structured_llm

    response=chain.invoke(
        {
            "resume_text":resume_text
        }
    )

    return response