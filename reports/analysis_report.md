# Cricket match data analysis

## Dataset and method

- Source file: `C:\cricket_analysis\data\teams_clean.csv`
- Rows: 745 batter-innings records; matched groups: 45
- Teams represented: 20
- Players represented after removing captain/keeper markers: 267
- Innings batting rows with an identifiable bowler-credited dismissal: 566
- Team aliases corrected for grouping: Afganistan → Afghanistan, Netherland → Netherlands, Zimbawe → Zimbabwe; trailing whitespace is stripped.
- Player strike rate is calculated as total runs divided by total balls faced × 100.
- Highest-scorer results retain ties. Team match totals use unique date/team-pair keys.
- Bowlers are credited only when dismissal text includes a bowler and is not a run out. Surname-to-roster mapping is applied only when it uniquely identifies a player.

## Important data limitations

The CSV is a batting scorecard: it contains no bowling overs, runs conceded, or bowling economy rate. Therefore economy rates cannot be calculated; the economy columns are intentionally blank. Question 7's wicket ranking is answered from credited dismissal text, but its economy-rate part is unavailable.

The match-impact score is a transparent **available-data index**, not a complete all-round rating. It uses percentile ranks of runs (25%), credited wickets (25%), strike rate (15%), boundary runs (10%), and player win rate (10%), renormalized over the available 85% weight. Economy (15%) is omitted because it is not present. Bowler labels that cannot be uniquely resolved to a roster name remain as written in dismissal text.

## Results

### 1. Top 10 batters by total runs

| Player           |   runs |   balls_faced |   innings |   strike_rate |
|:-----------------|-------:|--------------:|----------:|--------------:|
| Sahibzada Farhan |    383 |           235 |         5 |        162.98 |
| Brian Bennett    |    277 |           204 |         5 |        135.78 |
| Suryakumar Yadav |    265 |           175 |         6 |        151.43 |
| Aiden Markram    |    264 |           148 |         6 |        178.38 |
| Shimron Hetmyer  |    221 |           121 |         6 |        182.64 |
| Tim Seifert      |    216 |           137 |         6 |        157.66 |
| Pathum Nissanka  |    207 |           135 |         6 |        153.33 |
| Pavan Rathnayake |    205 |           132 |         6 |        155.30 |
| Ryan Rickelton   |    197 |           111 |         6 |        177.48 |
| Kusal Mendis     |    193 |           168 |         5 |        114.88 |

### 2. Top strike rates (at least 50 balls faced)

| Player              |   runs |   balls_faced |   strike_rate |
|:--------------------|-------:|--------------:|--------------:|
| Dasun Shanaka       |    135 |            64 |        210.94 |
| Mitchell Marsh      |    118 |            60 |        196.67 |
| Fakhar Zaman        |    109 |            58 |        187.93 |
| KamIndiau Mendis    |    101 |            54 |        187.04 |
| Sherfane Rutherford |    145 |            78 |        185.90 |
| Shimron Hetmyer     |    221 |           121 |        182.64 |
| Ben Manenti         |    138 |            77 |        179.22 |
| Aiden Markram       |    264 |           148 |        178.38 |
| Shubham Ranjane     |    178 |           100 |        178.00 |
| Ryan Rickelton      |    197 |           111 |        177.48 |

### 3. Most fours and sixes

- Most fours: **Sahibzada Farhan** (37).
- Most sixes: **Sahibzada Farhan** (18).

### 4. Team with most match wins

| team         |   matches |   wins |   losses |   win_rate_pct |
|:-------------|----------:|-------:|---------:|---------------:|
| South Africa |         6 |      6 |        0 |         100.00 |
| India        |         6 |      5 |        1 |          83.33 |
| West Indies  |         6 |      5 |        1 |          83.33 |
| New Zealand  |         6 |      4 |        2 |          66.67 |
| Pakistan     |         6 |      4 |        2 |          66.67 |
| England      |         5 |      4 |        1 |          80.00 |
| Sri Lanka    |         6 |      3 |        3 |          50.00 |
| Zimbabwe     |         5 |      3 |        2 |          60.00 |
| Afghanistan  |         4 |      2 |        2 |          50.00 |
| Australia    |         4 |      2 |        2 |          50.00 |

### 5. Highest run scorer in each match

| match_date          | player               | team         | opponent     |   runs |
|:--------------------|:---------------------|:-------------|:-------------|-------:|
| 2026-02-07 00:00:00 | Suryakumar Yadav     | India        | USA          |     84 |
| 2026-02-07 00:00:00 | Sahibzada Farhan     | Pakistan     | Netherlands  |     47 |
| 2026-02-07 00:00:00 | Shimron Hetmyer      | West Indies  | Scotland     |     64 |
| 2026-02-08 00:00:00 | Tim Seifert          | New Zealand  | Afghanistan  |     65 |
| 2026-02-08 00:00:00 | Kusal Mendis         | Sri Lanka    | Ireland      |     56 |
| 2026-02-09 00:00:00 | Navneet Dhaliwal     | Canada       | South Africa |     64 |
| 2026-02-09 00:00:00 | George Munsey        | Scotland     | Italy        |     84 |
| 2026-02-09 00:00:00 | Brian Bennett        | Zimbabwe     | Oman         |     48 |
| 2026-02-10 00:00:00 | Tim Seifert          | New Zealand  | UAE          |     89 |
| 2026-02-10 00:00:00 | Sahibzada Farhan     | Pakistan     | USA          |     73 |
| 2026-02-11 00:00:00 | Rahmanullah Gurbaz   | Afghanistan  | South Africa |     84 |
| 2026-02-11 00:00:00 | Marcus Stoinis       | Australia    | Ireland      |     45 |
| 2026-02-11 00:00:00 | Sherfane Rutherford  | West Indies  | England      |     76 |
| 2026-02-12 00:00:00 | Ishan Kishan         | India        | Namibia      |     61 |
| 2026-02-12 00:00:00 | Anthony Mosca        | Italy        | Nepal        |     62 |
| 2026-02-12 00:00:00 | Kusal Mendis         | Sri Lanka    | Oman         |     61 |
| 2026-02-13 00:00:00 | Matt Renshaw         | Australia    | Zimbabwe     |     65 |
| 2026-02-13 00:00:00 | Aryansh Sharma       | UAE          | Canada       |     74 |
| 2026-02-13 00:00:00 | Saiteja Mukkamalla   | USA          | Netherlands  |     79 |
| 2026-02-14 00:00:00 | Tom Banton           | England      | Scotland     |     63 |
| 2026-02-14 00:00:00 | LorCanada Tucker     | Ireland      | Oman         |     94 |
| 2026-02-14 00:00:00 | Aiden Markram        | South Africa | New Zealand  |     86 |
| 2026-02-15 00:00:00 | Suryakumar Yadav     | India        | Pakistan     |     84 |
| 2026-02-15 00:00:00 | Sanjay Krishnamurthi | USA          | Namibia      |     68 |
| 2026-02-15 00:00:00 | Shai Hope            | West Indies  | Nepal        |     61 |
| 2026-02-16 00:00:00 | Ben Manenti          | Italy        | England      |     60 |
| 2026-02-16 00:00:00 | Pathum Nissanka      | Sri Lanka    | Australia    |    100 |
| 2026-02-16 00:00:00 | Sohaib Khan          | UAE          | Afghanistan  |     68 |
| 2026-02-17 00:00:00 | Yuvraj Samra         | Canada       | New Zealand  |    110 |
| 2026-02-17 00:00:00 | Michael Jones        | Scotland     | Nepal        |     71 |
| 2026-02-18 00:00:00 | Shivam Dube          | India        | Netherlands  |     66 |
| 2026-02-18 00:00:00 | Sahibzada Farhan     | Pakistan     | Namibia      |    100 |
| 2026-02-18 00:00:00 | Alishan Sharafu      | UAE          | South Africa |     45 |
| 2026-02-19 00:00:00 | Ibrahim Zadran       | Afghanistan  | Canada       |     95 |
| 2026-02-19 00:00:00 | Shai Hope            | West Indies  | Italy        |     75 |
| 2026-02-19 00:00:00 | Brian Bennett        | Zimbabwe     | Sri Lanka    |     63 |
| 2026-02-20 00:00:00 | Mitchell Marsh       | Australia    | Oman         |     64 |
| 2026-02-22 00:00:00 | David Miller         | South Africa | India        |     63 |
| 2026-02-23 00:00:00 | Shimron Hetmyer      | West Indies  | Zimbabwe     |     85 |
| 2026-02-24 00:00:00 | Harry Brook          | England      | Pakistan     |    100 |
| 2026-02-25 00:00:00 | Mitchell Santner     | New Zealand  | Sri Lanka    |     47 |
| 2026-02-26 00:00:00 | Aiden Markram        | South Africa | West Indies  |     82 |
| 2026-02-26 00:00:00 | Brian Bennett        | Zimbabwe     | India        |     97 |
| 2026-02-27 00:00:00 | Glenn Phillips       | New Zealand  | England      |     39 |
| 2026-02-28 00:00:00 | Sahibzada Farhan     | Pakistan     | Sri Lanka    |    100 |

### 6. Chasing compared with batting first

| situation     |   team_innings |   average_team_runs |   median_team_runs |   wins |   win_rate_pct |
|:--------------|---------------:|--------------------:|-------------------:|-------:|---------------:|
| Batting first |             45 |              166.16 |             169.00 |     22 |          48.89 |
| Chasing       |             45 |              146.71 |             153.00 |     23 |          51.11 |

### 7. Top wicket takers

| bowler                |   wickets | economy_rate   |
|:----------------------|----------:|:---------------|
| Shadley van Schalkwyk |        17 | Unavailable    |
| Blessing Muzarabani   |        12 | Unavailable    |
| Marco Jansen          |        11 | Unavailable    |
| Ngidi                 |        11 | Unavailable    |
| Adil Rashid           |        10 | Unavailable    |
| Arshdeep Singh        |        10 | Unavailable    |
| Gudakesh Motie        |        10 | Unavailable    |
| Patel                 |        10 | Unavailable    |
| Brad Evans            |         9 | Unavailable    |
| Corbin Bosch          |         9 | Unavailable    |

Economy rates are blank because the source has no bowling overs or runs conceded.

### 8. Boundary runs and strike rates

Boundary runs = fours × 4 + sixes × 6. The table includes aggregate strike rate for comparison. Across all players, the mean aggregate strike rate is 110.77 and the median is 118.75.

| Player           |   boundary_runs |   fours |   sixes |   balls_faced |   strike_rate |
|:-----------------|----------------:|--------:|--------:|--------------:|--------------:|
| Sahibzada Farhan |             256 |      37 |      18 |           235 |        162.98 |
| Suryakumar Yadav |             186 |      27 |      13 |           175 |        151.43 |
| Aiden Markram    |             184 |      31 |      10 |           148 |        178.38 |
| Shimron Hetmyer  |             162 |      15 |      17 |           121 |        182.64 |
| Brian Bennett    |             160 |      31 |       6 |           204 |        135.78 |
| Tim Seifert      |             154 |      25 |       9 |           137 |        157.66 |
| Ryan Rickelton   |             134 |      17 |      11 |           111 |        177.48 |
| Finn Allen       |             128 |      14 |      12 |           109 |        173.39 |
| Ishan Kishan     |             126 |      15 |      11 |            91 |        172.53 |
| Pathum Nissanka  |             124 |      22 |       6 |           135 |        153.33 |

### 9. Top 20 player performance scores

Score = 100 × (40% run percentile + 25% strike-rate percentile + 15% four percentile + 10% six percentile + 10% balls-faced percentile).

| Player              |   player_performance_score |   runs |   strike_rate |   fours |   sixes |   balls_faced |
|:--------------------|---------------------------:|-------:|--------------:|--------:|--------:|--------------:|
| Aiden Markram       |                      97.25 |    264 |        178.38 |      31 |      10 |           148 |
| Shimron Hetmyer     |                      96.51 |    221 |        182.64 |      15 |      17 |           121 |
| Sahibzada Farhan    |                      96.29 |    383 |        162.98 |      37 |      18 |           235 |
| Ryan Rickelton      |                      95.53 |    197 |        177.48 |      17 |      11 |           111 |
| Finn Allen          |                      94.35 |    189 |        173.39 |      14 |      12 |           109 |
| Suryakumar Yadav    |                      93.65 |    265 |        151.43 |      27 |      13 |           175 |
| Shubham Ranjane     |                      93.56 |    178 |        178.00 |      11 |      11 |           100 |
| Tim Seifert         |                      93.56 |    216 |        157.66 |      25 |       9 |           137 |
| Ishan Kishan        |                      92.50 |    157 |        172.53 |      15 |      11 |            91 |
| Pavan Rathnayake    |                      91.88 |    205 |        155.30 |      20 |       7 |           132 |
| Glenn Phillips      |                      91.79 |    176 |        160.00 |      16 |       8 |           110 |
| Pathum Nissanka     |                      91.66 |    207 |        153.33 |      22 |       6 |           135 |
| Sherfane Rutherford |                      91.07 |    145 |        185.90 |       9 |      11 |            78 |
| Ben Manenti         |                      90.03 |    138 |        179.22 |      11 |       8 |            77 |
| Harry Brook         |                      89.84 |    161 |        157.84 |      15 |       6 |           102 |
| Tilak Varma         |                      89.71 |    151 |        158.95 |      15 |       7 |            95 |
| Hardik Pandya       |                      89.42 |    160 |        158.42 |       9 |      12 |           101 |
| Brian Bennett       |                      89.25 |    277 |        135.78 |      31 |       6 |           204 |
| David Miller        |                      88.88 |    146 |        162.22 |      10 |       8 |            90 |
| Shai Hope           |                      88.70 |    185 |        139.10 |      16 |       9 |           133 |

### 10. Top 10 all-round / match-impact scores

| player            |   match_impact_score |   runs |   wickets |   strike_rate | economy_rate   |   boundary_runs |   win_rate |
|:------------------|---------------------:|-------:|----------:|--------------:|:---------------|----------------:|-----------:|
| Jason Holder      |                87.95 |    104 |         8 |        176.27 | Unavailable    |              80 |       0.75 |
| Aiden Markram     |                87.74 |    264 |         1 |        178.38 | Unavailable    |             184 |       1.00 |
| Hardik Pandya     |                86.84 |    160 |         3 |        158.42 | Unavailable    |             108 |       0.83 |
| Dasun Shanaka     |                86.62 |    135 |         4 |        210.94 | Unavailable    |              94 |       0.40 |
| Shivam Dube       |                85.88 |    131 |         5 |        152.33 | Unavailable    |              84 |       0.80 |
| Will Jacks        |                85.30 |    131 |         3 |        172.37 | Unavailable    |              84 |       0.80 |
| Glenn Phillips    |                84.33 |    176 |         2 |        160.00 | Unavailable    |             112 |       0.60 |
| Shadab Khan       |                84.10 |     99 |         5 |        165.00 | Unavailable    |              60 |       0.80 |
| Rachin RavIndiara |                83.17 |    104 |         6 |        148.57 | Unavailable    |              62 |       0.75 |
| Sam Curran        |                82.55 |    136 |         5 |        128.30 | Unavailable    |              70 |       0.80 |

## Generated charts

- `visualizations/top_fours_sixes.png`
- `visualizations/highest_scorer_per_match.png`
- `visualizations/top_batters_runs.png`
- `visualizations/top_strike_rates.png`
- `visualizations/team_wins.png`
- `visualizations/chasing_vs_first.png`
- `visualizations/top_wicket_takers.png`
- `visualizations/boundary_runs.png`
- `visualizations/player_performance_score.png`
- `visualizations/match_impact_score.png`

All result tables are saved as CSV files under `outputs/`.
