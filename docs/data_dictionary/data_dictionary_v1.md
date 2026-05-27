# Data Dictionary v1

This is the first teaching-oriented data dictionary. It prioritizes readable names and plain-language definitions over source-native codes.

## Cross-dataset conventions

| Field | Definition |
|---|---|
| country | Human-readable country name after harmonization |
| iso_code | ISO alpha-3 country code |
| year | Calendar year |
| date | Observation date, usually month start for monthly data |
| data_quality_flag | Notes on missing values, interpolation, or non-comparable units |

## Global oil demand panel variables

| Variable | Plain-language definition | Expected source |
|---|---|---|
| oil_consumption | Total oil use for a country in a given year | OWID Energy Dataset |
| oil_consumption_per_capita | Oil use divided by population | Derived |
| real_oil_price | Inflation-adjusted oil price benchmark used for teaching | FRED plus CPI transformation |
| gdp | Real gross domestic product | World Bank |
| gdp_per_capita | Real GDP per person | World Bank or derived |
| gni_per_capita | Real gross national income per person | World Bank |
| population | Total population | World Bank |
| cpi_index | Consumer price index used for deflation | FRED or other documented source |
| urbanization | Share of population living in urban areas | World Bank |
| industry_share | Share of GDP from industry | World Bank |
| ev_sales | Number of electric cars sold | OWID or IEA |
| ev_sales_share | Share of new car sales that are electric | OWID or IEA |
| container_port_traffic | Annual container traffic in TEU | World Bank |

## U.S. gasoline demand variables

| Variable | Plain-language definition | Expected source |
|---|---|---|
| gasoline_consumption | U.S. finished motor gasoline product supplied, used as a consumption proxy | EIA |
| gasoline_price_nominal | Nominal retail gasoline price | EIA |
| gasoline_price_real | Inflation-adjusted gasoline price | EIA plus CPI transformation |
| disposable_income_real | Real disposable personal income | FRED |
| unemployment_rate | U.S. unemployment rate | FRED |
| industrial_production_index | Broad U.S. industrial activity index | FRED |
| vehicle_miles_traveled | Total road travel volume | FHWA if added |
| vehicle_stock | Number of registered vehicles | FHWA or alternative if added |
| recession_dummy | Indicator for recession periods | Derived |
| covid_dummy | Indicator for COVID disruption period | Derived |

## Naming rules

- Prefer readable names like `gasoline_price_real` instead of source codes.
- Keep transformed variables explicit using suffixes like `_real`, `_per_capita`, `_share`, and `_index`.
- If a variable is source-specific or experimental, note that in `data_quality_flag`.
