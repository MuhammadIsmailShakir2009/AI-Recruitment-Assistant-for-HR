"""
Module 3: LangChain Pipeline (PromptTemplate -> LLM -> OutputParser)
Module 4-8: Individual chains (summary, skill match, score, HR recommendation, interview Qs)
Module 9: Master structured-JSON chain that produces the full candidate analysis.
"""
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

from ai.llm import get_llm
from utils.prompts import (
    SUMMARY_PROMPT,
    SKILL_MATCH_PROMPT,
    MATCH_SCORE_PROMPT,
    HR_RECOMMENDATION_PROMPT,
    INTERVIEW_QUESTIONS_PROMPT,
    MASTER_JSON_PROMPT,
)
from utils.parser import parse_llm_json


def _run_chain(template_str: str, variables: dict, llm) -> str:
    prompt = PromptTemplate.from_template(template_str)
    chain = prompt | llm | StrOutputParser()
    return chain.invoke(variables)


# ---- Module 4: Resume Summary - Chain 1 ----
def run_summary_chain(resume_text: str, llm=None) -> str:
    llm = llm or get_llm()
    return _run_chain(SUMMARY_PROMPT, {"resume_text": resume_text}, llm)


# ---- Module 5: Skill Match - Chain 2 ----
def run_skill_match_chain(resume_text: str, jd_text: str, llm=None) -> str:
    llm = llm or get_llm()
    return _run_chain(
        SKILL_MATCH_PROMPT, {"resume_text": resume_text, "jd_text": jd_text}, llm
    )


# ---- Module 6: Match Score - Chain 3 ----
def run_match_score_chain(resume_text: str, jd_text: str, llm=None) -> str:
    llm = llm or get_llm()
    return _run_chain(
        MATCH_SCORE_PROMPT, {"resume_text": resume_text, "jd_text": jd_text}, llm
    )


# ---- Module 7: HR Recommendation - Chain 4 ----
def run_hr_recommendation_chain(
    resume_text: str, jd_text: str, match_score: str, missing_skills: str, llm=None
) -> str:
    llm = llm or get_llm()
    return _run_chain(
        HR_RECOMMENDATION_PROMPT,
        {
            "resume_text": resume_text,
            "jd_text": jd_text,
            "match_score": match_score,
            "missing_skills": missing_skills,
        },
        llm,
    )


# ---- Module 8: Interview Questions - Chain 5 ----
def run_interview_questions_chain(resume_text: str, jd_text: str, llm=None) -> str:
    llm = llm or get_llm()
    return _run_chain(
        INTERVIEW_QUESTIONS_PROMPT, {"resume_text": resume_text, "jd_text": jd_text}, llm
    )


# ---- Module 9: Master structured-JSON chain ----
def run_full_analysis(resume_text: str, jd_text: str, llm=None) -> dict:
    """
    Runs a single JSON-structured chain that returns summary, score, skills,
    recommendation, justification, and interview questions all at once.
    This is what the Streamlit app should call per candidate.
    """
    llm = llm or get_llm()
    raw_output = _run_chain(
        MASTER_JSON_PROMPT, {"resume_text": resume_text, "jd_text": jd_text}, llm
    )
    return parse_llm_json(raw_output)


def analyze_candidate(candidate_name: str, resume_text: str, jd_text: str, llm=None) -> dict:
    """
    Convenience wrapper used by the ranking table (Module 10): runs the full
    analysis and attaches the candidate name to the result dict.
    """
    result = run_full_analysis(resume_text, jd_text, llm=llm)
    result["candidate"] = candidate_name
    return result
