"""Run all cricket scorecard analyses and write their CSV, chart, and report outputs."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.all_rounder_analysis import all_rounder_scores, player_performance_scores
from src.batting_analysis import (
    boundary_leaders,
    highest_scorer_per_match,
    player_batting_totals,
)
from src.bowling_analysis import bowling_totals
from src.data_cleaning import load_dataset
from src.team_analysis import chase_comparison, team_results
from src.utils import markdown_table, project_root, write_csv
from src.visualization import create_visualizations


def run_analysis(dataset_path: Path | None = None) -> dict[str, object]:
    root = project_root()
    source = dataset_path or root / "data" / "teams_clean.csv"
    data = load_dataset(source)

    players = player_batting_totals(data)
    strike_rate_qualifiers = players.loc[players["balls_faced"] >= 50].sort_values(
        ["strike_rate", "runs"], ascending=False
    )
    top_batters = players.sort_values(["runs", "balls_faced"], ascending=False).head(10)
    match_scorers = highest_scorer_per_match(data)
    boundaries = boundary_leaders(players)
    teams = team_results(data)
    chase = chase_comparison(data)
    bowlers = bowling_totals(data)
    performance = player_performance_scores(players)
    impact = all_rounder_scores(data, players)
    most_fours = players.loc[players["fours"].eq(players["fours"].max())]
    most_sixes = players.loc[players["sixes"].eq(players["sixes"].max())]
    mean_player_strike_rate = players["strike_rate"].mean()
    median_player_strike_rate = players["strike_rate"].median()

    outputs = root / "outputs"
    tables = {
        "top_10_batters.csv": top_batters,
        "top_10_strike_rates_50_balls.csv": strike_rate_qualifiers.head(10),
        "highest_scorer_per_match.csv": match_scorers,
        "team_wins.csv": teams,
        "chasing_vs_batting_first.csv": chase,
        "top_10_wicket_takers.csv": bowlers.head(10),
        "boundary_run_leaders.csv": boundaries.head(20),
        "top_20_player_performance.csv": performance.head(20),
        "top_10_match_impact.csv": impact.head(10),
    }
    for filename, frame in tables.items():
        write_csv(frame, outputs / filename)

    charts = create_visualizations(
        players,
        teams,
        chase,
        bowlers,
        performance,
        impact,
        root / "visualizations",
        match_scorers,
    )

    credited_count = int(data["_Bowler"].notna().sum())
    match_count = int(data["_MatchId"].nunique())
    report = f"""# Cricket match data analysis

## Dataset and method

- Source file: `{source}`
- Rows: {len(data)} batter-innings records; matched groups: {match_count}
- Teams represented: {data["Team"].nunique()}
- Players represented after removing captain/keeper markers: {data["Player"].nunique()}
- Innings batting rows with an identifiable bowler-credited dismissal: {credited_count}
- Team aliases corrected for grouping: Afganistan → Afghanistan, Netherland → Netherlands, Zimbawe → Zimbabwe; trailing whitespace is stripped.
- Player strike rate is calculated as total runs divided by total balls faced × 100.
- Highest-scorer results retain ties. Team match totals use unique date/team-pair keys.
- Bowlers are credited only when dismissal text includes a bowler and is not a run out. Surname-to-roster mapping is applied only when it uniquely identifies a player.

## Important data limitations

The CSV is a batting scorecard: it contains no bowling overs, runs conceded, or bowling economy rate. Therefore economy rates cannot be calculated; the economy columns are intentionally blank. Question 7's wicket ranking is answered from credited dismissal text, but its economy-rate part is unavailable.

The match-impact score is a transparent **available-data index**, not a complete all-round rating. It uses percentile ranks of runs (25%), credited wickets (25%), strike rate (15%), boundary runs (10%), and player win rate (10%), renormalized over the available 85% weight. Economy (15%) is omitted because it is not present. Bowler labels that cannot be uniquely resolved to a roster name remain as written in dismissal text.

## Results

### 1. Top 10 batters by total runs

{markdown_table(top_batters[["Player", "runs", "balls_faced", "innings", "strike_rate"]], limit=10)}

### 2. Top strike rates (at least 50 balls faced)

{markdown_table(strike_rate_qualifiers[["Player", "runs", "balls_faced", "strike_rate"]].head(10))}

### 3. Most fours and sixes

- Most fours: **{", ".join(most_fours["Player"])}** ({int(players["fours"].max())}).
- Most sixes: **{", ".join(most_sixes["Player"])}** ({int(players["sixes"].max())}).

### 4. Team with most match wins

{markdown_table(teams.head(10))}

### 5. Highest run scorer in each match

{markdown_table(match_scorers[["match_date", "player", "team", "opponent", "runs"]])}

### 6. Chasing compared with batting first

{markdown_table(chase)}

### 7. Top wicket takers

{markdown_table(bowlers.head(10))}

Economy rates are blank because the source has no bowling overs or runs conceded.

### 8. Boundary runs and strike rates

Boundary runs = fours × 4 + sixes × 6. The table includes aggregate strike rate for comparison. Across all players, the mean aggregate strike rate is {mean_player_strike_rate:.2f} and the median is {median_player_strike_rate:.2f}.

{markdown_table(boundaries[["Player", "boundary_runs", "fours", "sixes", "balls_faced", "strike_rate"]], limit=10)}

### 9. Top 20 player performance scores

Score = 100 × (40% run percentile + 25% strike-rate percentile + 15% four percentile + 10% six percentile + 10% balls-faced percentile).

{markdown_table(performance[["Player", "player_performance_score", "runs", "strike_rate", "fours", "sixes", "balls_faced"]], limit=20)}

### 10. Top 10 all-round / match-impact scores

{markdown_table(impact[["player", "match_impact_score", "runs", "wickets", "strike_rate", "economy_rate", "boundary_runs", "win_rate"]], limit=10)}

## Generated charts

{chr(10).join(f"- `visualizations/{path.name}`" for path in charts)}

All result tables are saved as CSV files under `outputs/`.
"""
    report_path = root / "reports" / "analysis_report.md"
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(report, encoding="utf-8")
    return {"data": data, "tables": tables, "report": report_path, "charts": charts}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset",
        type=Path,
        help="Optional input CSV path (defaults to data/teams_clean.csv).",
    )
    arguments = parser.parse_args()
    result = run_analysis(arguments.dataset)
    sys.stdout.reconfigure(errors="replace")
    print(f"Analyzed {len(result['data'])} batting records.")
    print(f"CSV result tables: {len(result['tables'])}; charts: {len(result['charts'])}")
    print(f"Full report: {result['report']}\n")
    console_report = result["report"].read_text(encoding="utf-8")
    console_report = console_report.replace("→", "->").replace("×", "x")
    print(console_report)


if __name__ == "__main__":
    main()
