"""
AI Recruitment Assistant Dashboard for HR
Main Streamlit entry point.
"""
import streamlit as st

from components.sidebar import render_sidebar
from components.uploader import show_extracted_text, render_candidate_analysis
from components.ranking import render_ranking_table
from utils.pdf_reader import load_and_clean_pdf
from ai.chains import analyze_candidate
from ai.llm import get_llm

st.set_page_config(page_title="AI Recruitment Assistant", layout="wide")

st.title("🤖 AI Recruitment Assistant Dashboard")
st.caption("Upload a job description and one or more resumes to get AI-powered screening.")

if "results" not in st.session_state:
    st.session_state.results = []

jd_file, resume_files, analyze_clicked = render_sidebar()

if analyze_clicked:
    if not jd_file:
        st.error("Please upload a Job Description PDF before analyzing.")
    elif not resume_files:
        st.error("Please upload at least one resume PDF before analyzing.")
    else:
        try:
            llm = get_llm()
        except ValueError as e:
            st.error(str(e))
            st.stop()

        jd_text = load_and_clean_pdf(jd_file)
        show_extracted_text("Job Description", jd_text)

        st.session_state.results = []
        progress = st.progress(0, text="Starting analysis...")

        for i, resume_file in enumerate(resume_files):
            candidate_name = resume_file.name.rsplit(".", 1)[0]
            progress.progress(
                i / len(resume_files), text=f"Analyzing {candidate_name}..."
            )

            resume_text = load_and_clean_pdf(resume_file)

            with st.spinner(f"Running AI analysis for {candidate_name}..."):
                result = analyze_candidate(candidate_name, resume_text, jd_text, llm=llm)

            st.session_state.results.append(result)

        progress.progress(1.0, text="Analysis complete.")

st.markdown("---")

if st.session_state.results:
    st.header("🧠 AI Analysis")
    for result in st.session_state.results:
        render_candidate_analysis(result)

render_ranking_table(st.session_state.results)
