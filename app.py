from src.pdf_loader import extract_text_from_pdf
from src.analyser import analyse_resume

pages=extract_text_from_pdf("Ankit_Kumar_Saini_Resume (3).pdf")

resume_text=""

for page in pages:
    resume_text+=page["text"]+"\n"

analysis=analyse_resume(resume_text)
print("Summary:")
print(analysis.summary)

print("\nStrengths:")
print(analysis.strengths)

print("\nWeaknesses:")
print(analysis.weaknesses)

print("\nTechnical Skills:")
print(analysis.technical_skills)

print("\nATS Score:")
print(analysis.ats_score)

