# Data Collection Strategy v1

This document describes the first implementation strategy for building the oil demand teaching dataset.

## Guiding principle

The first build should maximize:

- public accessibility
- reproducibility
- interpretability for EMBA students
- compatibility with AI-assisted analysis

The first build should not maximize:

- econometric sophistication
- perfect global price measurement
- hard-to-reproduce proprietary data coverage

## Layered collection strategy

## Layer 1: Core Global Oil Demand Panel

Target unit:

- country-year

Target teaching use:

- demand function intuition
- income elasticity intuition
- cross-country comparison
- long-run pattern discussion

Collection priority:

1. OWID Energy Dataset for oil consumption and energy context
2. World Bank WDI for income, population, urbanization, and industry structure
3. FRED benchmark oil price plus CPI for a transparent first-pass real price measure

Why this combination works:

- OWID is easy to access and widely used in teaching
- World Bank offers standard macro indicators with stable APIs
- FRED provides simple public benchmark price and inflation series

Known limitation:

- `real_oil_price` will initially be a benchmark price, not a country-specific end-user oil price

## Layer 2: U.S. Gasoline Demand Time Series

Target unit:

- month

Target teaching use:

- short-run price sensitivity
- reduced-form demand regressions
- discussion of dynamic adjustment

Collection priority:

1. EIA for gasoline consumption proxy and retail gasoline price
2. FRED for CPI, real disposable income, unemployment, and industrial production
3. FHWA or other transport controls later if needed

Why this combination works:

- EIA is the authoritative U.S. energy source
- FRED provides clean macro controls with stable download links
- Monthly frequency is intuitive for teaching shocks and adjustment

Known limitation:

- EIA `product supplied` is a proxy for consumption, not direct end-user sales

## Layer 3: EV and Shipping / Trade Variables

Target teaching use:

- demand substitution stories
- structural change stories
- supplementary X variables from literature

Collection priority:

1. OWID EV series for first-pass EV variables
2. IEA explorer for richer EV details later
3. World Bank container port traffic for cross-country shipping proxy
4. UNCTAD connectivity or FRED industrial production as extensions

Why this combination works:

- EV substitution is easy to explain using sales share and stock concepts
- shipping activity is easier to teach than marine-fuel accounting

## Automation strategy

## Automate immediately

- OWID direct CSV downloads
- World Bank WDI ZIP downloads
- FRED direct CSV downloads

## Semi-automate in the next pass

- EIA API route selection and extraction
- IEA explorer extraction if needed beyond OWID mirrors
- UNCTAD bulk extraction

## Preserve manually verified fallback paths

- EIA web history pages for series validation
- portal links for sources that may change interface structure

## File flow

1. Download raw files into `data/raw/`
2. Standardize source-specific cleaned files into `data/processed/`
3. Merge teaching-ready datasets into `data/final/`
4. Document transformations in `docs/data_dictionary/`

## First-pass success criteria

- Download scripts run without modifying raw source files after save
- Cleaned tables use readable variable names
- Final panel and time series have documented units
- Every important variable has an identified source and transformation note

## Explicit assumptions in v1

- Annual aggregation is acceptable for the global panel.
- Monthly aggregation is preferred for U.S. gasoline demand.
- The first real oil price measure will use a benchmark nominal oil price deflated by U.S. CPI.
- Shipping proxies may enter before marine fuel demand if coverage is better.
