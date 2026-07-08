"""
Module 10: Ranking Candidates - build a sorted comparison table.
Module 11: Download Results - export ranking table as CSV.
"""
import pandas as pd
import streamlit as st


def build_ranking_dataframe(results: list) -> pd.DataFrame:
    """
    Takes a list of candidate analysis dicts (from ai.chains.analyze_candidate)
    and returns a ranking DataFrame sorted by score (descending).
    """
    rows = []
    for r in results:
        rows.append(
            {
                "Candidate": r.get("candidate", ""),
                "Score": r.get("score", 0),
                "Missing Skills": ", ".join(r.get("missing_skills", [])) or "—",
                "Recommendation": r.get("recommendation", ""),
            }
        )
    df = pd.DataFrame(rows)
    if not df.empty:
        df = df.sort_values(by="Score", ascending=False).reset_index(drop=True)
        df.index = df.index + 1
        df.index.name = "Rank"
    return df


def render_ranking_table(results: list):
    st.header("🏆 Ranking Dashboard")

    if not results:
        st.info("Run an analysis to see the ranking table here.")
        return

    df = build_ranking_dataframe(results)
    st.dataframe(df, use_container_width=True)

    csv_bytes = df.to_csv(index=True).encode("utf-8")
    st.download_button(
        label="⬇️ Export CSV",
        data=csv_bytes,
        file_name="candidate_ranking.csv",
        mime="text/csv",
        use_container_width=True,
    )
