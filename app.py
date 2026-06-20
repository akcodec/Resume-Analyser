import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.analyser import (
    analyse_resume,
    analyse_resume_against_jd
)

st.title("AI Resume Analyzer")

uploaded_file = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

job_description = st.text_area(
    "Paste Job Description"
)

analyze_button = st.button(
    "Analyze Resume"
)

if analyze_button:

    if uploaded_file is None:
        st.error("Please upload a PDF file.")

    elif not job_description.strip():
        st.error("Please provide a Job Description.")

    else:

        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        summary = analyse_resume(
            resume_text
        )

        jd_analysis = analyse_resume_against_jd(
            resume_text,
            job_description
        )

        st.subheader("Professional Summary")

        st.write(
            summary.summary
        )

        st.subheader("Strengths")

        for strength in summary.strengths:
            st.write(
                "✅",
                strength
            )

        st.subheader("Weaknesses")

        for weakness in summary.weaknesses:
            st.write(
                "⚠️",
                weakness
            )

        st.subheader("Technical Skills")

        for skill in summary.technical_skills:
            st.write(
                "🛠️",
                skill
            )

        st.metric(
            "ATS Score",
            jd_analysis.ats_score
        )

        st.subheader("Missing Skills")

        for skill in jd_analysis.missing_skills:
            st.write(
                "❌",
                skill
            )

        st.subheader("Suggestions")

        for suggestion in jd_analysis.suggestions:
            st.write(
                "💡",
                suggestion
            )