"""Team results and batting-first versus chasing comparisons."""

from __future__ import annotations

import pandas as pd


def team_innings(data: pd.DataFrame) -> pd.DataFrame:
    innings = (
        data.groupby(["_MatchId", "Date", "Team", "_Opponent"], as_index=False)
        .agg(
            team_runs=("R", "sum"),
            chase=("Chase", "first"),
            win=("Win", "first"),
            batter_rows=("Player", "size"),
        )
        .rename(
            columns={
                "_MatchId": "match_id",
                "Date": "match_date",
                "Team": "team",
                "_Opponent": "opponent",
            }
        )
    )
    return innings


def team_results(data: pd.DataFrame) -> pd.DataFrame:
    innings = team_innings(data)
    results = (
        innings.groupby("team", as_index=False)
        .agg(matches=("match_id", "nunique"), wins=("win", "sum"))
        .sort_values(["wins", "matches", "team"], ascending=[False, False, True])
        .reset_index(drop=True)
    )
    results["losses"] = results["matches"] - results["wins"]
    results["win_rate_pct"] = results["wins"].div(results["matches"]).mul(100)
    return results


def chase_comparison(data: pd.DataFrame) -> pd.DataFrame:
    innings = team_innings(data)
    innings["situation"] = innings["chase"].map({0: "Batting first", 1: "Chasing"})
    return (
        innings.groupby("situation", as_index=False)
        .agg(
            team_innings=("match_id", "size"),
            average_team_runs=("team_runs", "mean"),
            median_team_runs=("team_runs", "median"),
            wins=("win", "sum"),
            win_rate_pct=("win", "mean"),
        )
        .assign(win_rate_pct=lambda table: table["win_rate_pct"] * 100)
        .sort_values("situation")
        .reset_index(drop=True)
    )
