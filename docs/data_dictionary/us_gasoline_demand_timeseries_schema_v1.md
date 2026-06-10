# U.S. Gasoline Demand Time Series Schema v1

Target file: `data/final/us_gasoline_demand_timeseries.csv`

Unit of observation: `month` in the first build

Purpose:

- short-run price sensitivity teaching
- dynamic demand intuition
- macro control examples
- simple elasticity regressions for class
- textbook-style short-run / long-run gasoline demand extension

## Proposed columns

| Variable name | Type | Unit | Role | Notes |
|---|---|---|---|---|
| date | date | YYYY-MM-DD | identifier | Monthly period start date |
| year | int | year | identifier | Derived |
| month | int | month | identifier | Derived |
| gasoline_consumption | float | barrels per day or gallons | dependent variable candidate | Prefer consistent EIA product-supplied measure |
| gasoline_price_nominal | float | USD per gallon | key independent variable | Source likely EIA |
| cpi_index | float | index | deflator | FRED CPI |
| gasoline_price_real | float | real USD per gallon | transformed variable | Derived from nominal price and CPI |
| disposable_income_real | float | billions chained USD | control | FRED DSPIC96 |
| unemployment_rate | float | percent | control | FRED UNRATE |
| industrial_production_index | float | index | control | FRED INDPRO |
| vehicle_miles_traveled | float | miles | optional control | Add if source is stable |
| vehicle_stock | float | vehicles | optional control | Add if source is stable |
| recession_dummy | int | 0 or 1 | teaching control | Can be derived from NBER recession dates |
| covid_dummy | int | 0 or 1 | teaching control | Suggested start: 2020-03 to 2021-12, subject to review |
| data_quality_flag | string | text | validation | Missingness and aggregation notes |

## Design notes

- Keep both nominal and real gasoline prices.
- Monthly frequency is better than annual for short-run teaching.
- Product supplied is a proxy for consumption, not direct pump sales.
- Dynamic models should be framed as reduced-form teaching examples.
- If the classroom goal is short-run versus long-run elasticity, use a partial-adjustment or ARDL-style specification with lagged consumption and seasonal controls.
- Do not interpret the proxy series as direct retail demand without stating the measurement caveat.
