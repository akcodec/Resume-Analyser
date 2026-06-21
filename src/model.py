from pydantic import BaseModel

class ResumeAnalysis(BaseModel):
    summary:str
    strengths:list[str]
    weaknesses:list[str]
    technical_skills:list[str]

class ResumeJDAnalysis(BaseModel):
    ats_score:int
    missing_skills:list[str]
    strengths:list[str]
    suggestions:list[str]