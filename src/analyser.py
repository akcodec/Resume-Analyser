# this will provide the summary
from src.llm import get_llm
from src.prompts import resume_summary_prompt

def analyse_resume(resume_text):

    llm=get_llm()
    chain=resume_summary_prompt|llm

    response=chain.invoke(
        {
            "resume_text":resume_text
        }
    )

    return response.content