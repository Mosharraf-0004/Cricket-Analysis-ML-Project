"""Streamlit dashboard for the generated cricket analysis results."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from main import run_analysis
from src.utils import project_root


st.set_page_config(page_title="Cricket Match Analysis", layout="wide")
st.title("Cricket Match Analysis")
root = project_root()
report_path = root / "reports" / "analysis_report.md"
if not report_path.exists():
    with st.spinner("Generating analysis from the supplied dataset..."):
        run_analysis()

st.caption("Results are calculated from the supplied batting scorecard. Bowling economy is unavailable in the source.")
tables_dir = root / "outputs"

def show_table(filename: str, title: str) -> None:
    st.subheader(title)
    path = tables_dir / filename
    if not path.is_file():
        st.error(f"Required output is missing: {path}")
        return
    st.dataframe(pd.read_csv(path), width="stretch", hide_index=True)


tabs = st.tabs(["Batting", "Teams", "Bowling & all-round", "Report"])
with tabs[0]:
    show_table("top_10_batters.csv", "Top 10 batters")
    show_table("top_10_strike_rates_50_balls.csv", "Strike rate leaders (minimum 50 balls)")
    show_table("boundary_run_leaders.csv", "Boundary run leaders")
    for image in ("top_batters_runs.png", "top_strike_rates.png", "top_fours_sixes.png", "boundary_runs.png"):
        path = root / "visualizations" / image
        if path.is_file():
            st.image(str(path), width="stretch")
with tabs[1]:
    show_table("team_wins.csv", "Team wins")
    show_table("chasing_vs_batting_first.csv", "Chasing versus batting first")
    show_table("highest_scorer_per_match.csv", "Highest scorer in each match")
    for image in ("team_wins.png", "highest_scorer_per_match.png", "chasing_vs_first.png"):
        path = root / "visualizations" / image
        if path.is_file():
            st.image(str(path), width="stretch")
with tabs[2]:
    show_table("top_10_wicket_takers.csv", "Credited wicket takers (economy unavailable)")
    show_table("top_20_player_performance.csv", "Player performance score")
    show_table("top_10_match_impact.csv", "Available-data match impact")
    for image in ("top_wicket_takers.png", "player_performance_score.png", "match_impact_score.png"):
        path = root / "visualizations" / image
        if path.is_file():
            st.image(str(path), width="stretch")
with tabs[3]:
    st.markdown(report_path.read_text(encoding="utf-8"))
