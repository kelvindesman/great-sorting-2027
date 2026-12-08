# The Great Sorting 2027: data and charts

Data behind **The Great Sorting 2027**, the LokerDollar Labour Desk's forecast for Indonesia's job market.

**Read the full report:** [English](https://lokerdollar.com/en/research/great-sorting-2027?utm_source=github&utm_medium=social&utm_campaign=great-sorting-2027) · [Bahasa Indonesia](https://lokerdollar.com/id/research/great-sorting-2027?utm_source=github&utm_medium=social&utm_campaign=great-sorting-2027)

The headline: between August 2025 and August 2026, Indonesia's open unemployment rate fell from 4.85% to 4.75%, while underemployment (working under 35 hours a week and wanting more) rose from 7.91% to 8.68% of workers, about 1.25 million more people. BPS, following the ILO standard, counts anyone who worked one hour in the reference week as employed.

## Reproduce the main charts

```
python3 redraw.py
```

Standard library only. It writes three SVGs to `out/`:

| File | What it shows | Inputs |
|---|---|---|
| `hero.svg` | Change in unemployed and underemployed people, Aug 2025 to Aug 2026 | `data/official-bps-sakernas.csv` |
| `unemployment-rate.svg` | Open unemployment rate every August, 2019 to 2026 | `data/official-bps-sakernas.csv` |
| `glints-advertised-pay.svg` | Median advertised monthly pay on Glints in October 2026 rupiah, 2021 to 2026 | `data/advertised-pay-indonesia-2026-11.csv` |

The two changes in `hero.svg` are derived, as the report explains: the August 2025 underemployed count is 7.91% of 146.54 million employed, and the August 2025 unemployed count comes from the labour force implied by 146.54 million employed at a 4.85% rate. With inputs rounded as published, the fall in unemployed people lies between about 76,000 and 103,000.

## Data

| File | Contents |
|---|---|
| `official-bps-sakernas.csv` | The official BPS figures the report cites, with their source (not LokerDollar data) |
| `advertised-pay-indonesia-2026-11.csv` | Advertised pay by board and year: ads, ads stating pay, median, quartiles, 95% interval, real median |
| `indonesia-company-hiring-trends-2026-11.csv` | Hiring trends by industry and company size |
| `ai-keywords-by-year-2026-11.csv`, `ai-keywords-indonesia-global-2026-11.csv` | AI terms in job ads by year, Indonesian boards against Hacker News "Who is hiring" posts |
| `ai-workflows-indonesia-2026-11.csv` | Generative-AI tools requested in ordinary-role ads |

Every LokerDollar file is an aggregate we computed. No job-ad text, titles, company names or links are included.

## What the job-ad data can and cannot show

The archive comes from Wayback Machine captures of public job boards, so "share of ads" means a share of captured listings. Advertised pay is not paid pay. Board mix changes over time, and several findings rest on small samples. The report's method section lists every source and caveat.

## Licence and corrections

The five LokerDollar CSVs are our own aggregates, released under CC BY 4.0: cite "LokerDollar, The Great Sorting 2027" and link lokerdollar.com. `official-bps-sakernas.csv` restates figures published by BPS and the outlets named in its `source` column; reuse them under their publishers' terms. Code: MIT.

Found an error? Open an issue. Corrections are listed in the report's revision log.
