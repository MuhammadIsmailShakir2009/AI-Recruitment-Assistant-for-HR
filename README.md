



# AI Recruitment Assistant Dashboard for HR

<img width="1366" height="768" alt="Screenshot (3196)" src="https://github.com/user-attachments/assets/a301f281-3f14-415b-9af9-c7eef24e576d" />


A Streamlit web app that helps HR teams screen resumes automatically using
Google Gemini (via LangChain). Upload a job description and one or more
resumes, and the app produces a summary, skill match, match score, interview
questions, and an HR hire/interview/reject recommendation for each candidate,
plus a sortable, exportable ranking table.

## Features

- Upload Job Description (PDF)
- Upload one or multiple resumes (PDF)
- AI analysis per candidate:
  - Resume Summary
  - Match Score (0-100%)
  - Matching / Missing / Extra Skills
  - Interview Questions (technical + HR)
  - HR Recommendation (Hire / Interview / Reject) with justification
- Candidate ranking table sorted by score
- CSV export of the ranking table

## Folder Structure

```
AI-Recruitment-Assistant/
├── app.py                  # Streamlit entry point
├── requirements.txt
├── .env                     # Your Gemini API key goes here
├── components/
│   ├── sidebar.py           # Upload widgets (Module 1)
│   ├── uploader.py          # Extracted-text display + analysis cards
│   └── ranking.py           # Ranking table + CSV export (Modules 10-11)
├── utils/
│   ├── pdf_reader.py        # PDF extraction + cleaning (Module 2)
│   ├── prompts.py           # Prompt templates (Modules 4-9)
│   └── parser.py            # Safe JSON parsing (Module 9)
├── ai/
│   ├── llm.py                # Gemini LLM setup
│   └── chains.py             # LangChain pipeline (Modules 3-9)
├── data/                     # Put sample resumes / JDs here
└── outputs/                  # Exported CSVs land here
```

## Setup

1. Create a virtual environment and install dependencies:

   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. Get a Gemini API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
   and add it to the `.env` file:

   ```
   GOOGLE_API_KEY=your_actual_key_here
   ```

3. Run the app:

   ```bash
   streamlit run app.py
   ```

## Usage

1. In the sidebar, upload a **Job Description** PDF.
2. Choose **Single Resume** or **Multiple Resumes** and upload the resume(s).
3. Click **Analyze Resume(s)**.
4. Review each candidate's AI analysis card.
5. Scroll down to the **Ranking Dashboard** to compare and rank all
   candidates, then click **Export CSV** to download the results.

## Sample Data

Add at least 5 sample resumes and 2 sample job descriptions (as PDFs) to the
`data/` folder for testing and for the demo video.

## Notes

- This build intentionally implements only the core deliverables from the
  project spec (Modules 1-11). The "Future Implementations" (radar charts,
  chat-with-resume/RAG, voice summary, email drafts, auth, database
  integration) are out of scope for this version.
