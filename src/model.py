from pydantic import BaseModel

class ResumeAnalysis(BaseModel):
    summary:str
    strengths:list[str]
    weaknesses:list[str]
    technical_skills:list[str]
    ats_score:int