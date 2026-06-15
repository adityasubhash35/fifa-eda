# FIFA World Cup — Exploratory Data Analysis

![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-2.0-lightblue?logo=pandas)
![Matplotlib](https://img.shields.io/badge/Matplotlib-3.7-orange)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

> An end-to-end exploratory data analysis of FIFA World Cup history (1930–2022) using Python — uncovering winner trends, goal patterns, team performance, home advantage, and tournament evolution.

---

## Project Overview

This project analyses 4 datasets covering 21 FIFA World Cups, 900+ tournament matches, 17,769 international matches, and the complete 2022 Qatar World Cup fixture list. The goal is to extract meaningful insights about the world's biggest football tournament through data cleaning, transformation, and visualisation.

This is an entry-level data analytics portfolio project built using Python in a Jupyter Notebook environment.

---

## Key Insights

- **Brazil** is the most successful nation with **5 World Cup titles**
- **Germany and Italy** are the next most successful with 4 titles each
- The highest goals in a single tournament was **171 goals** at France 1998
- The all-time average goals per match is **3.08**
- **Home advantage is real** — teams average 1.72 goals at home vs 1.17 away in international matches
- The tournament expanded from **13 teams in 1930 to 32 teams from 1998 onwards**
- The **2026 World Cup** will expand further to 48 teams for the first time

---

## Charts Generated

| # | Chart | Dataset Used |
|---|-------|-------------|
| 1 | Most World Cup Wins (All Time) | world_cups |
| 2 | Total Goals Scored Per World Cup | world_cups |
| 3 | Qualified Teams Over Time | world_cups |
| 4 | Top 10 Countries by Matches Played | world_cup_matches |
| 5 | Average Goals Per Match — Historical Trend | world_cups |
| 6 | Most World Cup Final Appearances | world_cups |
| 7 | 2022 World Cup Matches by Stage | 2022_world_cup_matches |
| 8 | Home vs Away Goals in International Matches | international_matches |

---

## Project Structure

```
fifa-eda/
│
├── data/
│   ├── world_cups.csv
│   ├── world_cup_matches.csv
│   ├── international_matches.csv
│   └── 2022_world_cup_matches.csv
│
├── charts/
│   ├── chart1_most_winners.png
│   ├── chart2_goals_per_wc.png
│   ├── chart3_qualified_teams.png
│   ├── chart4_matches_played.png
│   ├── chart5_avg_goals.png
│   ├── chart6_finals_appearances.png
│   ├── chart7_2022_stages.png
│   └── chart8_home_away.png
│
├── notebook/
│   ├── FIFA_EDA.ipynb
│   └── fifa_eda.py
│
└── README.md
```

---

## Technologies Used

- **Python 3.8+**
- **Pandas** — data loading, cleaning, and transformation
- **Matplotlib** — custom chart styling and rendering
- **NumPy** — numerical computations
- **Jupyter Notebook** — interactive analysis environment

---

## How to Run This Project

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/fifa-eda.git
cd fifa-eda
```

### 2. Install dependencies
```bash
pip install pandas matplotlib numpy jupyter notebook
```

### 3. Add the datasets
Place all 4 CSV files inside the `data/` folder:
- `world_cups.csv`
- `world_cup_matches.csv`
- `international_matches.csv`
- `2022_world_cup_matches.csv`

### 4. Run the notebook
```bash
jupyter notebook notebook/FIFA_EDA.ipynb
```
Or open directly in VS Code with the Jupyter extension.

---

## Datasets

| File | Rows | Description |
|------|------|-------------|
| world_cups.csv | 21 | One row per World Cup tournament (1930–2018) |
| world_cup_matches.csv | 900 | All historical World Cup match results |
| international_matches.csv | 17,769 | All international football matches since 1872 |
| 2022_world_cup_matches.csv | 64 | All 2022 Qatar World Cup fixtures |

---

## Skills Demonstrated

- Multi-dataset loading and merging with Pandas
- Data cleaning and feature engineering
- Time-series and historical trend analysis
- Aggregation and groupby operations
- Custom dark-themed data visualisation with Matplotlib
- Insight communication through charts and annotations

---

## Author

**Aditya Subhash**
Master of Information Technology | Data Analyst

- Email: adityasubhash35@gmail.com
- LinkedIn: [linkedin.com/in/adityasubhash](https://linkedin.com/in/adityasubhash)
- GitHub: [github.com/adityasubhash35](https://github.com/adityasubhash35)

---

## License

This project is open source and available under the [MIT License](LICENSE).
