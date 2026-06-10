# Global Oil Demand Panel Schema v1

Target file: `data/final/global_oil_demand_panel.csv`

Unit of observation: `country-year`

Purpose:

- oil demand function teaching examples
- income elasticity comparisons
- long-run trend analysis
- cross-country panel intuition
- textbook-style short-run / long-run elasticity extension

## Proposed columns

| Variable name | Type | Unit | Role | Notes |
|---|---|---|---|---|
| country | string | text | identifier | Standard country name after harmonization |
| iso_code | string | ISO3 | identifier | Prefer ISO alpha-3 |
| year | int | year | identifier | Calendar year |
| oil_consumption | float | TWh or equivalent source unit | dependent variable candidate | Keep source unit documented |
| oil_consumption_per_capita | float | per person | transformed variable | Derived after merge |
| real_oil_price | float | constant-price index or USD | key independent variable | Construction method must be documented |
| gdp | float | constant USD | key independent variable | Real GDP |
| gdp_per_capita | float | constant USD per person | transformed variable | Derived or sourced |
| gni_per_capita | float | constant USD per person | optional independent variable | Useful for income/development comparisons |
| population | float | persons | scaling variable | Core denominator |
| cpi_index | float | index | deflator | Use documented base year |
| urbanization | float | percent | structural control | Urban population share |
| industry_share | float | percent of GDP | structural control | Industrial structure proxy |
| ev_sales | float | vehicles | optional X variable | Later merge candidate |
| ev_sales_share | float | percent | optional X variable | Later merge candidate |
| container_port_traffic | float | TEU | optional X variable | Trade proxy |
| data_quality_flag | string | text | validation | Missingness or transformation notes |

## Design notes

- Preserve original source units in processed files before standardizing for teaching use.
- Keep `oil_consumption` and `oil_consumption_per_capita` side by side.
- If `real_oil_price` is based on a global benchmark, label it clearly as a benchmark rather than a country retail price.
- Avoid adding too many structural controls in the first teaching version.
- If the classroom goal is short-run versus long-run elasticity, add a lagged dependent variable or distributed-lag structure instead of treating the benchmark oil price as a country-specific retail price.
- Do not pair a full year fixed effect with the benchmark oil price when estimating the price coefficient, because the price is common across countries.
