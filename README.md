# Life Expectancy in Sweden, Poland and Uganda, 2000–2015

Does spending more on health make people live longer? This group project compares three countries at different stages of development (a developed, an emerging and a developing economy) using the WHO life expectancy dataset on Kaggle. It asks whether health expenditure as a share of GDP is correlated with life expectancy, whether gains level off as spending grows, and how both changed between 2000 and 2015.

Written in spring 2023 by **Anders Skråmestø, Gard Lindås Nordli, Kristofer DeYoung and Lars Hilden**. The report is kept in a separate private repository.

![Life expectancy by country](figures/LEbyCountry.png)

## Findings

| Question | Answer |
| --- | --- |
| How did life expectancy change? | Up in all three: Uganda +15.7 years (46.6 to 62.3), Poland +3.8, Sweden +2.8. |
| How did health expenditure change? | Sweden 7.3% to 10.8% of GDP, Poland 5.3% to 6.4%, Uganda flat at about 5.1% (with a peak of 8.8% in 2010). |
| Is health expenditure correlated with life expectancy? | Positively, but less than GDP per capita is. Pearson's R: Sweden 0.86, Poland 0.65, Uganda 0.44. The country with the largest gain in life expectancy, Uganda, had the weakest link to spending. |
| Is that correlation causal? | The data cannot show it. All three variables rise over time; correlating year-on-year changes instead gives \|r\| below 0.2 in every country. |
| Do gains level off? | For GDP per capita, yes: the data follow a logarithmic Preston curve, with life expectancy rising steeply up to about $10,000 per head and slowly after. The three countries leave gaps in the curve (no data between about $14,000 and $27,000). |

The hypothesis that a higher share of GDP spent on health raises life expectancy is therefore not supported. Rising income, and the many things that come with it, fits the data better.

![Preston curve fitted to the data](figures/prestonCurve.png)

## Data

[Life Expectancy (WHO)](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who) on Kaggle: 193 countries, 2000–2015, 22 variables, compiled from the WHO Global Health Observatory and UN data. The file is in [`data/life_expectancy_who.csv`](data/life_expectancy_who.csv).

The dataset has known errors, so the three countries' values were corrected before the analysis:

- GDP per capita and population values that were off by a factor of 10, 100 or 1,000 were rescaled.
- A few population and life expectancy values were replaced by hand.
- *Total expenditure*, which the dataset defines as government health spending as a share of total government spending, was replaced with health expenditure as a share of GDP.

Every correction is in the notebook. The corrected table is [`data/corrected_three_countries.csv`](data/corrected_three_countries.csv).

Sweden's step from 8.3% to 10.4% of GDP in 2011 is partly a break in the national statistics: Statistics Sweden notes its figures before and after 2011 are not fully comparable.

## Repository

| Path | What it is |
| --- | --- |
| [`notebooks/analysis_2023.ipynb`](notebooks/analysis_2023.ipynb) | The original 2023 analysis: data corrections, charts, correlations, Preston curve, population forecasts |
| [`src/check_results.py`](src/check_results.py) | Reproduces every number in the report from the corrected table, including the 2026 additions |
| `data/` | Raw Kaggle file and the corrected three-country table |
| `figures/` | Charts used in the report |
| [`sync-figures.sh`](sync-figures.sh) | Copies the charts into the report's private repo (see below) |

```bash
pip install -r requirements.txt
python src/check_results.py
```

## 2026 revision

The analysis was re-run in December 2026 and the report checked against it. All results reproduced. The report was corrected where it differed:

- Three numbers were fixed: Uganda's 2009–2010 rise in health spending, the average growth in life expectancy, and the years of the largest spending increases.
- A table correlating life expectancy with health expenditure was added, since the first research question asks for it.
- A note was added that the correlations mostly reflect shared trends over time.
- The Preston curve is now described for income rather than health spending.

## The report

The report's LaTeX source is in the private, Overleaf-linked repository `COMPARISON-OF-LIFE-EXPECTANCY-IN-SWEDEN-UGANDA-AND-POLAND-Group-`. After re-running the analysis, `./sync-figures.sh` copies the charts in `figures/` into a clone of it and pushes them; then in Overleaf choose Menu → GitHub → **Pull changes**.
