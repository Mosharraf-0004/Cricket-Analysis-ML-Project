"""Batting aggregates answering the player-performance questions."""

from __future__ import annotations

import pandas as pd


def player_batting_totals(data: pd.DataFrame) -> pd.DataFrame:
    players = (
        data.groupby("Player", as_index=False)
        .agg(
            runs=("R", "sum"),
            balls_faced=("B", "sum"),
            fours=("4s", "sum"),
            sixes=("6s", "sum"),
            innings=("R", "size"),
            match_wins=("Win", "sum"),
            win_rate=("Win", "mean"),
        )
    )
    players["strike_rate"] = (
        players["runs"].div(players["balls_faced"].where(players["balls_faced"] != 0)).mul(100)
    )
    players["boundary_runs"] = players["fours"] * 4 + players["sixes"] * 6
    return players


def highest_scorer_per_match(data: pd.DataFrame) -> pd.DataFrame:
    innings = data.loc[:, ["_MatchId", "Date", "Team", "_Opponent", "Player", "R"]]
    top_runs = innings.groupby("_MatchId")["R"].transform("max")
    result = innings.loc[innings["R"].eq(top_runs)].copy()
    result = result.rename(
        columns={
            "_MatchId": "match_id",
            "Date": "match_date",
            "Team": "team",
            "_Opponent": "opponent",
            "Player": "player",
            "R": "runs",
        }
    )
    return result.sort_values(["match_date", "team", "player"]).reset_index(drop=True)


def boundary_leaders(players: pd.DataFrame) -> pd.DataFrame:
    result = players.copy()
    result["boundary_strike_rate"] = (
        result["boundary_runs"].div(result["balls_faced"].where(result["balls_faced"] != 0)).mul(100)
    )
    return result.sort_values(
        ["boundary_runs", "strike_rate", "runs"], ascending=False
    ).reset_index(drop=True)
