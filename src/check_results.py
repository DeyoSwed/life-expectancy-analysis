"""Reproduce the paper's figures from the corrected data.

Reads data/corrected_three_countries.csv (written from the notebook's
corrected table: Sweden, Poland and Uganda, 2000-2015) and prints:
- change in life expectancy and health expenditure per country
- correlation tables: GDP vs health expenditure, life expectancy vs GDP,
  life expectancy vs health expenditure (Pearson, Spearman, Kendall)
- the same correlations on year-on-year changes, which remove the shared
  upward trend
- linear population forecasts for 2025

Run from the repository root:  python src/check_results.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

DATA = Path(__file__).resolve().parents[1] / "data" / "corrected_three_countries.csv"

COLS = {
    "Country": "country",
    "Year": "year",
    "Life expectancy ": "life_exp",
    "corrected_GDP": "gdp_pc",
    "corrected_Population": "population",
    "Total expenditure": "health_exp",
}


def correlations(df: pd.DataFrame, x: str, y: str) -> pd.DataFrame:
    rows = {"Overall": df}
    rows.update({c: g for c, g in df.groupby("country")})
    out = {
        name: {
            "Pearson": stats.pearsonr(g[x], g[y])[0],
            "Spearman": stats.spearmanr(g[x], g[y])[0],
            "Kendall": stats.kendalltau(g[x], g[y])[0],
        }
        for name, g in rows.items()
    }
    return pd.DataFrame(out).T.round(4)


def main() -> None:
    df = pd.read_csv(DATA).rename(columns=COLS).sort_values(["country", "year"])

    print("Change 2000-2015")
    first = df[df.year == 2000].set_index("country")
    last = df[df.year == 2015].set_index("country")
    change = pd.DataFrame({
        "life_exp_2000": first.life_exp,
        "life_exp_2015": last.life_exp,
        "life_exp_years": last.life_exp - first.life_exp,
        "life_exp_pct": 100 * (last.life_exp / first.life_exp - 1),
        "health_exp_pct": 100 * (last.health_exp / first.health_exp - 1),
        "population_pct": 100 * (last.population / first.population - 1),
        "gdp_pc_pct": 100 * (last.gdp_pc / first.gdp_pc - 1),
    }).round(2)
    print(change.to_string())
    print(f"mean life expectancy growth {change.life_exp_pct.mean():.2f}%, "
          f"mean health expenditure growth {change.health_exp_pct.mean():.2f}%\n")

    for x, y, title in [
        ("gdp_pc", "health_exp", "GDP per capita vs health expenditure (% of GDP)"),
        ("life_exp", "gdp_pc", "Life expectancy vs GDP per capita"),
        ("life_exp", "health_exp", "Life expectancy vs health expenditure (% of GDP)"),
    ]:
        print(title)
        print(correlations(df, x, y).to_string(), "\n")

    print("Pearson correlation of year-on-year changes (trend removed)")
    rows = {}
    for c, g in df.groupby("country"):
        d = g[["life_exp", "gdp_pc", "health_exp"]].diff().dropna()
        rows[c] = {
            "life_exp~gdp_pc": d.life_exp.corr(d.gdp_pc),
            "gdp_pc~health_exp": d.gdp_pc.corr(d.health_exp),
            "life_exp~health_exp": d.life_exp.corr(d.health_exp),
        }
    print(pd.DataFrame(rows).T.round(2).to_string(), "\n")

    print("Linear population forecast for 2025")
    for c, g in df.groupby("country"):
        slope, intercept = np.polyfit(g.year, g.population, 1)
        print(f"  {c}: {slope * 2025 + intercept:,.0f}")


if __name__ == "__main__":
    main()
