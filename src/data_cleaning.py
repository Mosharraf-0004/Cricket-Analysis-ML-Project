"""Load and normalize the supplied batting scorecard dataset."""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "Date", "Team", "Vs", "Player", "Dismissal", "R", "B", "4s", "6s",
    "SR", "Chase", "Win",
}

TEAM_ALIASES = {
    "afganistan": "Afghanistan",
    "netherland": "Netherlands",
    "zimbawe": "Zimbabwe",
}


def clean_player_name(value: object) -> str:
    """Remove scorecard role markers so a player's innings aggregate is stable."""
    name = str(value).strip()
    name = re.sub(r"\s*\(c\)\s*", " ", name, flags=re.IGNORECASE)
    name = re.sub(r"(?:†|‡|\*|â€[†‡ ])", "", name)
    name = re.sub(r"\s+", " ", name)
    return name.strip()


def canonical_team(value: object, known_teams: set[str]) -> str:
    team = str(value).strip()
    alias = TEAM_ALIASES.get(team.casefold())
    if alias:
        return alias
    by_casefold = {name.casefold(): name for name in known_teams}
    return by_casefold.get(team.casefold(), team)


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Read the CSV and derive a stable match key without changing the source."""
    source = Path(path)
    if not source.is_file():
        raise FileNotFoundError(f"Dataset not found: {source}")

    data = pd.read_csv(source, encoding="utf-8-sig")
    missing = REQUIRED_COLUMNS.difference(data.columns)
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(sorted(missing))}")

    data = data.copy()
    data["Date"] = pd.to_datetime(data["Date"], format="%d.%m.%y", errors="coerce")
    if data["Date"].isna().any():
        bad_dates = data.loc[data["Date"].isna(), "Date"].index.tolist()
        raise ValueError(f"Unparseable match dates on CSV rows: {bad_dates[:10]}")

    for column in ("R", "B", "4s", "6s", "SR", "Chase", "Win"):
        data[column] = pd.to_numeric(data[column], errors="coerce")
    if data[["R", "B", "4s", "6s", "Chase", "Win"]].isna().any().any():
        raise ValueError("A required numeric scorecard value could not be parsed.")

    teams = set(data["Team"].astype(str).str.strip())
    data["Team"] = data["Team"].map(lambda value: canonical_team(value, teams))
    data["_Opponent"] = data["Vs"].map(lambda value: canonical_team(value, teams))
    data["Player"] = data["Player"].map(clean_player_name)
    data["_MatchId"] = data.apply(
        lambda row: "|".join(
            [row["Date"].strftime("%Y-%m-%d")]
            + sorted((row["Team"], row["_Opponent"]))
        ),
        axis=1,
    )
    data["_Bowler"] = data["Dismissal"].map(extract_credited_bowler)
    return data


def extract_credited_bowler(dismissal: object) -> str | None:
    """Return a bowler only for dismissal text that credits the bowler."""
    text = str(dismissal).strip()
    if not text or text.casefold() == "not out" or text.casefold().startswith("run out"):
        return None
    match = re.search(r"\bb\s+(.+?)\s*$", text, flags=re.IGNORECASE)
    if not match:
        return None
    bowler = re.sub(r"\s+", " ", match.group(1)).strip(" ,()")
    return bowler or None


def canonicalize_bowler(value: str, player_names: set[str]) -> str:
    """Resolve a surname to a full roster name only when the match is unique."""
    normalized = clean_player_name(value)
    exact = {name.casefold(): name for name in player_names}
    if normalized.casefold() in exact:
        return exact[normalized.casefold()]
    candidates = [
        name for name in player_names
        if name.casefold().endswith(" " + normalized.casefold())
    ]
    return candidates[0] if len(candidates) == 1 else normalized
