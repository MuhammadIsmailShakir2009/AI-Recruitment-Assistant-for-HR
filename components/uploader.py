"""
Module 2: Display extracted resume/JD text.
Also renders the per-candidate AI Analysis card (Modules 4-8 combined via Module 9 JSON).
"""
import streamlit as st


def show_extracted_text(label: str, text: str, expanded: bool = False):
    with st.expander(f"📄 {label} - Extracted Text", expanded=expanded):
        st.text_area("Text", text, height=200, disabled=True, label_visibility="collapsed")


def render_candidate_analysis(result: dict):
    """
    Renders one candidate's full AI analysis: summary, match score, missing
    skills, interview questions, HR recommendation + justification.
    """
    name = result.get("candidate", "Candidate")
    score = result.get("score", 0)
    recommendation = result.get("recommendation", "N/A")

    badge_color = {"Hire": "🟢", "Interview": "🟡", "Reject": "🔴"}.get(recommendation, "⚪")

    st.subheader(f"{badge_color} {name} — {score}% match — {recommendation}")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Resume Summary**")
        st.write(result.get("summary", ""))

        st.markdown("**Skill Match**")
        st.write("✅ Matching:", ", ".join(result.get("matching_skills", [])) or "—")
        st.write("❌ Missing:", ", ".join(result.get("missing_skills", [])) or "—")
        st.write("➕ Extra:", ", ".join(result.get("extra_skills", [])) or "—")

    with col2:
        st.markdown("**HR Recommendation**")
        st.write(f"**{recommendation}**")
        st.caption(result.get("justification", ""))

        st.markdown("**Interview Questions**")
        iq = result.get("interview_questions", {})
        st.write("Technical:")
        for i, q in enumerate(iq.get("technical", []), 1):
            st.write(f"{i}. {q}")
        st.write("HR:")
        for i, q in enumerate(iq.get("hr", []), 1):
            st.write(f"{i}. {q}")

    st.divider()
