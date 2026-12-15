"""Generate plot image files for the analysis outputs."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def _bar_chart(
    frame: pd.DataFrame,
    label: str,
    value: str,
    title: str,
    ylabel: str,
    path: Path,
    *,
    limit: int = 10,
) -> None:
    selected = frame.dropna(subset=[value]).sort_values(value, ascending=False).head(limit)
    if selected.empty:
        return
    fig, axis = plt.subplots(figsize=(11, max(5, len(selected) * 0.42)))
    axis.barh(selected[label].astype(str), selected[value], color="#168aad")
    axis.set_title(title)
    axis.set_xlabel(ylabel)
    axis.invert_yaxis()
    fig.tight_layout()
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=160, bbox_inches="tight")
    plt.close(fig)


def create_visualizations(
    players: pd.DataFrame,
    team_results: pd.DataFrame,
    chase: pd.DataFrame,
    bowlers: pd.DataFrame,
    performance: pd.DataFrame,
    impact: pd.DataFrame,
    output_dir: Path,
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    targets = [
        (players, "Player", "runs", "Top 10 batters by total runs", "Runs", "top_batters_runs.png", 10),
        (players.loc[players["balls_faced"] >= 50], "Player", "strike_rate", "Top strike rates (minimum 50 balls)", "Strike rate", "top_strike_rates.png", 10),
        (team_results, "team", "wins", "Team wins", "Matches won", "team_wins.png", 20),
        (chase, "situation", "average_team_runs", "Average runs by innings situation", "Average team runs", "chasing_vs_first.png", 2),
        (bowlers, "bowler", "wickets", "Top 10 bowlers by credited wickets", "Wickets", "top_wicket_takers.png", 10),
        (players, "Player", "boundary_runs", "Top boundary run scorers", "Runs from fours and sixes", "boundary_runs.png", 10),
        (performance, "Player", "player_performance_score", "Top 20 player performance scores", "Score (0-100)", "player_performance_score.png", 20),
        (impact, "player", "match_impact_score", "Top 10 available-data match impact scores", "Score (0-100)", "match_impact_score.png", 10),
    ]
    paths = []
    for frame, label, value, title, ylabel, filename, limit in targets:
        path = output_dir / filename
        _bar_chart(frame, label, value, title, ylabel, path, limit=limit)
        if path.exists():
            paths.append(path)
    return paths
