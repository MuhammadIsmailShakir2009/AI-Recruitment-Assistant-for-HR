"""
Module 3/4/5/6/7/8: Prompt templates used by the LangChain pipeline.
Each function returns a string template with {resume_text} / {jd_text} placeholders.
"""

# Module 4: Resume Summary - Chain 1
SUMMARY_PROMPT = """You are an expert technical recruiter.
Read the resume below and extract a concise candidate summary.

Resume:
{resume_text}

Return ONLY the summary as short bullet points covering:
- Education (degree, field)
- Total years of experience
- Key technical skills
- Notable projects or achievements

Do not include any other commentary.
"""

# Module 5: Skill Matching - Chain 2
SKILL_MATCH_PROMPT = """You are comparing a candidate's resume against a job description.

Job Description:
{jd_text}

Resume:
{resume_text}

Identify:
1. Matching Skills: skills in the resume that are explicitly required in the JD.
2. Missing Skills: skills required in the JD that are NOT found in the resume.
3. Extra Skills: skills the candidate has that are not required by the JD but may add value.

Return the result as three clearly labeled lists: "Matching Skills:", "Missing:", "Extra:".
"""

# Module 6: Match Score - Chain 3
MATCH_SCORE_PROMPT = """You are scoring how well a candidate's resume matches a job description.

Job Description:
{jd_text}

Resume:
{resume_text}

Based on skills overlap, relevant experience, and education fit, give a single overall
match score as a percentage from 0 to 100.

Return ONLY the number followed by a percent sign, e.g. "89%". No explanation.
"""

# Module 7: HR Recommendation - Chain 4
HR_RECOMMENDATION_PROMPT = """You are an HR hiring manager reviewing a candidate.

Job Description:
{jd_text}

Resume:
{resume_text}

Match Score: {match_score}
Missing Skills: {missing_skills}

Give a hiring recommendation of exactly one of: "Hire", "Interview", or "Reject".
Then give a short (1-3 sentence) justification referencing specific strengths or gaps.

Format:
Recommendation: <Hire/Interview/Reject>
Reason: <justification>
"""

# Module 8: Interview Questions - Chain 5
INTERVIEW_QUESTIONS_PROMPT = """You are preparing an interview for the candidate below,
based on their resume and the job description.

Job Description:
{jd_text}

Resume:
{resume_text}

Generate:
- 4 Technical interview questions tailored to this candidate's stated skills and the JD.
- 3 HR / behavioral interview questions.

Format:
Technical:
1. ...
2. ...
3. ...
4. ...

HR:
1. ...
2. ...
3. ...
"""

# Module 9: Structured JSON output - combines all chains into one schema
JSON_SCHEMA_INSTRUCTIONS = """Return your answer as a single valid JSON object only,
with no markdown fences and no extra commentary, matching this schema exactly:

{{
  "summary": "string",
  "score": 0,
  "matching_skills": [],
  "missing_skills": [],
  "extra_skills": [],
  "recommendation": "Hire | Interview | Reject",
  "justification": "string",
  "interview_questions": {{
    "technical": [],
    "hr": []
  }}
}}
"""

MASTER_JSON_PROMPT = """You are an AI recruitment assistant. Analyze the candidate resume
against the job description and produce a complete structured analysis.

Job Description:
{jd_text}

Resume:
{resume_text}

""" + JSON_SCHEMA_INSTRUCTIONS
