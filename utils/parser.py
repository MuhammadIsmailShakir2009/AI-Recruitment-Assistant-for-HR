"""
Module 9: Structured Output parsing.
Takes raw LLM text (which should be JSON, but may be wrapped in markdown fences
or have stray text) and safely parses it into a Python dict.
"""
import json
import re


DEFAULT_RESULT = {
    "summary": "",
    "score": 0,
    "matching_skills": [],
    "missing_skills": [],
    "extra_skills": [],
    "recommendation": "Reject",
    "justification": "Could not parse model output.",
    "interview_questions": {"technical": [], "hr": []},
}


def _strip_code_fences(text: str) -> str:
    text = text.strip()
    text = re.sub(r"^```(json)?", "", text, flags=re.IGNORECASE).strip()
    text = re.sub(r"```$", "", text).strip()
    return text


def _extract_json_block(text: str) -> str:
    """Grab the first {...} block in case the model added extra text."""
    match = re.search(r"\{.*\}", text, flags=re.DOTALL)
    return match.group(0) if match else text


def parse_llm_json(raw_text: str) -> dict:
    """
    Safely parse an LLM's JSON response into a dict, falling back to
    DEFAULT_RESULT (merged with any partial data) on failure.
    """
    cleaned = _strip_code_fences(raw_text)
    cleaned = _extract_json_block(cleaned)

    try:
        data = json.loads(cleaned)
    except json.JSONDecodeError:
        result = dict(DEFAULT_RESULT)
        result["summary"] = raw_text[:500]
        result["justification"] = "Raw model output could not be parsed as JSON."
        return result

    result = dict(DEFAULT_RESULT)
    result.update(data)

    # Normalize score to an int 0-100
    try:
        score = result.get("score", 0)
        if isinstance(score, str):
            score = int(re.sub(r"[^\d]", "", score) or 0)
        result["score"] = max(0, min(100, int(score)))
    except (ValueError, TypeError):
        result["score"] = 0

    # Ensure interview_questions has the right shape
    iq = result.get("interview_questions") or {}
    if not isinstance(iq, dict):
        iq = {}
    iq.setdefault("technical", [])
    iq.setdefault("hr", [])
    result["interview_questions"] = iq

    for list_field in ("matching_skills", "missing_skills", "extra_skills"):
        if not isinstance(result.get(list_field), list):
            result[list_field] = []

    return result
