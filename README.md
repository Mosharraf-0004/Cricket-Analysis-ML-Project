# Cricket Match Analysis

A Python project for exploring batting scorecards, comparing team results, and ranking player performances. It generates CSV summaries, chart images, a written report, and an interactive Streamlit dashboard.

> **Dataset note:** This project uses a copy of the supplied CSV at `data/teams_clean.csv`. It does not modify the original dataset.

## Features

- Answers 10 batting, team, bowling, and player-performance questions
- Prints the analysis report in the terminal
- Exports results as CSV files
- Creates eight visualizations
- Provides an interactive Streamlit dashboard
- Normalizes known team-name spelling and whitespace variations for grouping

## Project structure

```text
cricket_analysis/
├── data/
│   └── teams_clean.csv
├── src/
│   ├── data_cleaning.py
│   ├── batting_analysis.py
│   ├── bowling_analysis.py
│   ├── team_analysis.py
│   ├── all_rounder_analysis.py
│   ├── visualization.py
│   └── utils.py
├── outputs/             # Generated CSV result tables
├── visualizations/      # Generated PNG charts
├── reports/             # Generated analysis report
├── main.py              # Analysis command-line entry point
├── dashboard.py         # Streamlit dashboard
└── requirements.txt
```

## Requirements

- Python 3.10 or later
- Packages listed in [`requirements.txt`](requirements.txt)

## Getting started

Run these commands from the project directory in PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

If PowerShell prevents environment activation, you can invoke the environment's Python directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Run the analysis

```powershell
python main.py
```

The script prints the full report, then saves updated tables, charts, and the report to their respective folders.

To analyze a different CSV without replacing the included dataset:

```powershell
python main.py --dataset "C:\path\to\your_dataset.csv"
```

## Launch the dashboard

After installing the requirements, run:

```powershell
streamlit run dashboard.py
```

The dashboard displays the generated analysis tables, charts, and report. If outputs have not yet been generated, it runs the analysis when opened.

## Generated results

| Location | Contents |
| --- | --- |
| `outputs/` | CSV tables for batting leaders, match top scorers, team wins, chase comparison, wicket takers, boundary runs, performance scores, and match-impact scores |
| `visualizations/` | PNG charts for the key rankings and comparisons |
| `reports/analysis_report.md` | Full answers, methodology, and dataset caveats |

## Scoring and data limitations

- Aggregate batting strike rate is calculated as `total runs / total balls faced * 100`.
- Boundary runs are calculated as `fours * 4 + sixes * 6`.
- Credited wickets are inferred from dismissal descriptions; run outs are not credited to bowlers.
- The supplied CSV does **not** contain bowling overs or runs conceded. Bowling economy rates therefore cannot be calculated and are shown as unavailable.
- The match-impact score is an available-data index, not a complete all-round rating. Its formula and included components are documented in the generated report.

## Academic project

- This project is of (BCA57205) Machine Learning of 5th sem of MD MOSHARRAF ANSARI.
