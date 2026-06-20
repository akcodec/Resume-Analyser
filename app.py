from src.pdf_loader import extract_text_from_pdf
from src.analyser import analyse_resume

pages=extract_text_from_pdf("Ankit_Kumar_Saini_Resume (3).pdf")

resume_text=""

for page in pages:
    resume_text+=page["text"]+"\n"

summary=analyse_resume(resume_text)
print(summary)

