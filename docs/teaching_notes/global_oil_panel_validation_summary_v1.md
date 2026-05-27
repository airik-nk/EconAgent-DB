# Global Oil Panel Validation Summary v1

## What this report checks

- overall panel size
- country coverage
- variable coverage
- teaching-sample recommendation

## Overall summary

- Full panel rows: 10,039
- Full panel countries: 186
- Full panel year range: 1960 to 2024
- Oil consumption observed from: 1965 to 2024
- Teaching sample rows: 2,964
- Teaching sample countries: 69
- Teaching sample year range: 1980 to 2024

## Recommended teaching sample

- Use `data/final/global_oil_demand_panel_teaching_v1.csv` for first-pass class exercises.
- Rule used: `year >= 1980` and non-missing `oil_consumption`, `gdp`, and `population`.
- Why: this balances long-run coverage with cleaner macro and demand coverage.
- Current benchmark oil price coverage in the full panel: 71.1%.
- Interpretation note: `real_oil_price` is a benchmark price based on FRED WTI deflated by U.S. CPI, not a country-specific end-user oil price.

## Variable coverage

| variable | non_missing_count | coverage_pct |
| --- | --- | --- |
| oil_consumption | 4465 | 44.5 |
| gdp | 8678 | 86.4 |
| gdp_per_capita | 8678 | 86.4 |
| gni_per_capita | 4789 | 47.7 |
| population | 9459 | 94.2 |
| urbanization | 9459 | 94.2 |
| industry_share | 7028 | 70.0 |
| container_port_traffic | 2334 | 23.2 |
| real_oil_price | 7142 | 71.1 |

## Coverage by period

| period | rows | countries | oil_coverage_pct | gdp_coverage_pct | population_coverage_pct |
| --- | --- | --- | --- | --- | --- |
| 1960_1979 | 1915 | 101 | 51.7 | 76.7 | 93.0 |
| 1980_1989 | 1674 | 173 | 42.4 | 82.5 | 94.3 |
| 1990_1999 | 1826 | 184 | 43.3 | 87.7 | 94.5 |
| 2000_2009 | 1845 | 185 | 42.8 | 90.9 | 94.6 |
| 2010_2019 | 1858 | 186 | 42.5 | 92.2 | 94.6 |
| 2020_2024 | 921 | 186 | 42.9 | 90.8 | 94.6 |

## Teaching note

- This dataset is appropriate for descriptive analysis, panel plots, per-capita transformations, and simple regression demonstrations.
- It is now suitable for first-pass price sensitivity teaching, with the caveat that the price measure is a global benchmark rather than a country retail price.