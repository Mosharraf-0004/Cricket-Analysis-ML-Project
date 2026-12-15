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
    match_scorers: pd.DataFrame | None = None,
) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)

    fours_sixes = players.sort_values(
        ["fours", "sixes", "runs"], ascending=False
    ).head(10).copy()
    fours_sixes["boundary_count_label"] = (
        fours_sixes["Player"].astype(str)
    )

    fig, axis = plt.subplots(figsize=(12, 7))
    y_positions = range(len(fours_sixes))
    axis.barh(
        [y for y in y_positions],
        fours_sixes["fours"],
        color="#2a9d8f",
        label="Fours",
    )
    axis.barh(
        [y for y in y_positions],
        fours_sixes["sixes"],
        left=fours_sixes["fours"],
        color="#e9c46a",
        label="Sixes",
    )
    axis.set_yticks(list(y_positions), fours_sixes["boundary_count_label"])
    axis.invert_yaxis()
    axis.set_title("Top 10 players by fours and sixes")
    axis.set_xlabel("Boundary count")
    axis.legend(loc="lower right")
    fours_sixes_path = output_dir / "top_fours_sixes.png"
    fig.tight_layout()
    fours_sixes_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fours_sixes_path, dpi=160, bbox_inches="tight")
    plt.close(fig)

    if match_scorers is not None and not match_scorers.empty:
        match_leaders = match_scorers.sort_values(
            ["runs", "player"], ascending=[False, True]
        ).head(20).copy()
        match_leaders["match_label"] = (
            pd.to_datetime(match_leaders["match_date"]).dt.strftime("%b %d")
            + "\n"
            + match_leaders["player"].astype(str)
        )
        match_fig, match_axis = plt.subplots(
            figsize=(12, max(6, len(match_leaders) * 0.38))
        )
        match_axis.barh(
            match_leaders["match_label"],
            match_leaders["runs"],
            color="#168aad",
        )
        match_axis.set_title("Highest run scorers in each match (top 20)")
        match_axis.set_xlabel("Runs")
        match_axis.invert_yaxis()
        match_fig.tight_layout()
        match_scorers_path = output_dir / "highest_scorer_per_match.png"
        match_fig.savefig(match_scorers_path, dpi=160, bbox_inches="tight")
        plt.close(match_fig)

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
    paths = [fours_sixes_path]
    if match_scorers is not None and not match_scorers.empty:
        paths.append(match_scorers_path)
    for frame, label, value, title, ylabel, filename, limit in targets:
        path = output_dir / filename
        _bar_chart(frame, label, value, title, ylabel, path, limit=limit)
        if path.exists():
            paths.append(path)
    return paths
