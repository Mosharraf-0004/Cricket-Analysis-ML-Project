"""Player performance and available-data match-impact indices."""

from __future__ import annotations

import pandas as pd

from .data_cleaning import canonicalize_bowler


def _percentile(series: pd.Series, *, ascending: bool = True) -> pd.Series:
    return series.rank(method="average", pct=True, ascending=ascending).fillna(0)


def player_performance_scores(players: pd.DataFrame) -> pd.DataFrame:
    result = players.copy()
    result = result.loc[result["balls_faced"] > 0].copy()
    result["player_performance_score"] = 100 * (
        0.40 * _percentile(result["runs"])
        + 0.25 * _percentile(result["strike_rate"])
        + 0.15 * _percentile(result["fours"])
        + 0.10 * _percentile(result["sixes"])
        + 0.10 * _percentile(result["balls_faced"])
    )
    return result.sort_values(
        ["player_performance_score", "runs"], ascending=False
    ).reset_index(drop=True)


def all_rounder_scores(data: pd.DataFrame, players: pd.DataFrame) -> pd.DataFrame:
    roster = set(players["Player"].astype(str))
    wickets = data.loc[data["_Bowler"].notna(), ["_Bowler"]].copy()
    wickets["player"] = wickets["_Bowler"].map(
        lambda name: canonicalize_bowler(name, roster)
    )
    wicket_totals = wickets.groupby("player").size().rename("wickets")

    result = players.rename(columns={"Player": "player"}).set_index("player").join(
        wicket_totals
    )
    result["wickets"] = result["wickets"].fillna(0).astype(int)
    result["economy_rate"] = pd.NA
    result["match_impact_score"] = 100 * (
        0.25 * _percentile(result["runs"])
        + 0.25 * _percentile(result["wickets"])
        + 0.15 * _percentile(result["strike_rate"])
        + 0.10 * _percentile(result["boundary_runs"])
        + 0.10 * _percentile(result["win_rate"])
    ) / 0.85
    return (
        result.reset_index()
        .sort_values(
            ["match_impact_score", "runs", "wickets"],
            ascending=[False, False, False],
        )
        .reset_index(drop=True)
    )
