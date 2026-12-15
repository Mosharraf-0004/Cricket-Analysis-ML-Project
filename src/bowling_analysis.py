"""Bowling wickets inferred from batter dismissal text."""

from __future__ import annotations

import pandas as pd

from .data_cleaning import canonicalize_bowler


def bowling_totals(data: pd.DataFrame) -> pd.DataFrame:
    credited = data.loc[data["_Bowler"].notna(), ["_Bowler", "B"]].copy()
    if credited.empty:
        return pd.DataFrame(columns=["bowler", "wickets", "economy_rate"])

    roster = set(data["Player"].dropna().astype(str))
    credited["bowler"] = credited["_Bowler"].map(
        lambda name: canonicalize_bowler(name, roster)
    )
    result = (
        credited.groupby("bowler", as_index=False)
        .agg(wickets=("bowler", "size"))
        .sort_values(["wickets", "bowler"], ascending=[False, True])
        .reset_index(drop=True)
    )
    result["economy_rate"] = pd.NA
    return result
