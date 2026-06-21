import streamlit as st

from src.pdf_loader import extract_text_from_pdf
from src.analyser import (analyse_resume,analyse_resume_against_jd)

st.title("AI Resume Analyzer")

if "summary" not in st.session_state:
    st.session_state.summary = None

if "jd_analysis" not in st.session_state:
    st.session_state.jd_analysis = None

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

        st.error(
            "Please upload a PDF file."
        )

    elif not job_description.strip():

        st.error(
            "Please enter Job Description."
        )

    else:

        resume_text = extract_text_from_pdf(
            uploaded_file
        )

        st.session_state.summary = (
            analyse_resume(
                resume_text
            )
        )

        st.session_state.jd_analysis = (
            analyse_resume_against_jd(
                resume_text,
                job_description
            )
        )
if st.session_state.summary:

    st.subheader("Professional Summary")
    st.write(st.session_state.summary.summary)

    st.subheader("Strengths")

    for strength in st.session_state.summary.strengths:
        st.write("✅", strength)

    st.subheader("Weaknesses")

    for weakness in st.session_state.summary.weaknesses:
        st.write("⚠️", weakness)

    st.subheader("Technical Skills")

    for skill in st.session_state.summary.technical_skills:
        st.write("🛠️", skill)


if st.session_state.jd_analysis:

    st.metric(
        "ATS Score",
        st.session_state.jd_analysis.ats_score
    )

    st.subheader("Missing Skills")

    for skill in st.session_state.jd_analysis.missing_skills:
        st.write("❌", skill)

    st.subheader("Suggestions")

    for suggestion in st.session_state.jd_analysis.suggestions:
        st.write("💡", suggestion)