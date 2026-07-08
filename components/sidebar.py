"""
Module 1: Sidebar UI - Upload Job Description + Resume(s)
"""
import streamlit as st


def render_sidebar():
    """
    Renders the sidebar with JD upload and resume upload (single or multiple).
    Returns (jd_file, resume_files: list, analyze_clicked: bool)
    """
    st.sidebar.header("📋 Upload Documents")

    jd_file = st.sidebar.file_uploader(
        "Job Description (PDF)", type=["pdf"], key="jd_uploader"
    )

    st.sidebar.markdown("---")

    upload_mode = st.sidebar.radio(
        "Resume Upload Mode", ["Single Resume", "Multiple Resumes"], horizontal=False
    )

    if upload_mode == "Single Resume":
        single_resume = st.sidebar.file_uploader(
            "Resume (PDF)", type=["pdf"], key="single_resume_uploader"
        )
        resume_files = [single_resume] if single_resume else []
    else:
        resume_files = st.sidebar.file_uploader(
            "Resumes (PDF) - select multiple",
            type=["pdf"],
            accept_multiple_files=True,
            key="multi_resume_uploader",
        ) or []

    st.sidebar.markdown("---")
    analyze_clicked = st.sidebar.button("🔍 Analyze Resume(s)", use_container_width=True)

    return jd_file, resume_files, analyze_clicked
