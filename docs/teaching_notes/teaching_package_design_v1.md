# Teaching Package Design v1

This document turns the current project into three teaching-ready packages that are simple enough for MBA/EMBA students and also structured enough for AI-agent collaboration.

## Design goals

- Keep each package small enough to open and understand quickly.
- Prefer public, stable, and well-documented sources.
- Avoid heavy cleaning and avoid hidden transformations.
- Make the variable roles obvious for both teachers and AI agents.
- Use one package per teaching layer instead of one giant mixed dataset.

## Recommended package structure

### Package 1: Global Oil Demand Panel

Target file:

- `data/final/global_oil_demand_panel_teaching_v1.csv`

Recommended use:

- country comparisons
- income elasticity intuition
- long-run demand patterns
- simple panel-regression teaching

Why this file is teacher-friendly:

- country-year structure is easy to explain
- the teaching sample already removes the most awkward missingness
- core variables are already standardized and labeled in readable English

### Package 2: U.S. Gasoline Monthly Series

Target file:

- `data/final/us_gasoline_demand_timeseries.csv`

Recommended use:

- short-run demand
- time-series intuition
- price and income response
- recession and COVID discussion

Why this file is student-friendly:

- one row per month
- the data are already aligned across EIA and FRED
- the dataset already includes `real` and `nominal` price versions

### Teacher notes

- use this package to show short-run demand adjustment with macro controls
- explain that monthly data often need seasonality control and/or lagged terms
- tell students that the EIA series is a proxy, not a direct retail sales measure

### TA notes

- check whether students remember to distinguish nominal and real gasoline prices
- check whether they drop the proxy caveat in conclusions
- check whether they handle seasonality or month effects when required

### AI-agent notes

- ask the agent to keep nominal and real prices both visible
- ask the agent to flag the proxy nature of gasoline consumption
- ask the agent to report whether the model is static or dynamic

### Package 3: EV and Trade Extension

Target file:

- `data/final/ev_trade_extension.csv`

Recommended use:

- energy transition discussion
- substitution away from oil
- trade / logistics proxy discussion

Why this file is AI-agent-friendly:

- only three analytic columns plus identifiers
- no complex reshaping
- no deep join logic exposed to students

## How to read these packages

- Package 1 is the cross-country entry point.
- Package 2 is the short-run U.S. entry point.
- Package 3 is optional extension material.
- Route A means the repo stays on the current public-data backbone and improves the teaching logic without adding new datasets.

## What this project is

- a teaching-oriented extension of the textbook logic
- a transparent public-data workflow
- a dataset package that AI agents can use with explicit variable definitions

## What this project is not

- not a claim that the repo reproduces the textbook sample exactly
- not a country-specific retail fuel price dataset
- not a direct measurement of final consumer gasoline purchases
- not a fully estimated academic paper with all identification choices locked down

## Role-specific guides

- Student: [`student_guide_v1.md`](C:\Users\vicky\Documents\AI%20EMBA%20石油資料集\docs\teaching_notes\student_guide_v1.md)
- Teacher: [`teacher_guide_v1.md`](C:\Users\vicky\Documents\AI%20EMBA%20石油資料集\docs\teaching_notes\teacher_guide_v1.md)
- TA: [`ta_guide_v1.md`](C:\Users\vicky\Documents\AI%20EMBA%20石油資料集\docs\teaching_notes\ta_guide_v1.md)
- AI agent: [`ai_agent_guide_v1.md`](C:\Users\vicky\Documents\AI%20EMBA%20石油資料集\docs\teaching_notes\ai_agent_guide_v1.md)

## Package 1 details

### Observation unit

- country-year

### Recommended analysis sample

- `data/final/global_oil_demand_panel_teaching_v1.csv`
- 2,964 rows
- 69 countries
- year range: 1980 to 2024

### Variables

Core columns:

- `country`
- `iso_code`
- `year`
- `oil_consumption`
- `gdp`
- `gdp_per_capita`
- `gni_per_capita`
- `population`
- `urbanization`
- `industry_share`
- `container_port_traffic`
- `wti_price_nominal_usd_per_barrel`
- `cpi_index`
- `real_oil_price`
- `oil_consumption_per_capita`
- `data_quality_flag`
- `teaching_sample_flag`

### Missingness

In the teaching sample:

- `oil_consumption`: 0.0%
- `gdp`: 0.0%
- `gdp_per_capita`: 0.0%
- `population`: 0.0%
- `real_oil_price`: 10.9%

Interpretation:

- the sample is intentionally filtered so the main teaching variables are complete
- the price series is a benchmark oil price, so some years can still be missing

### Good teaching message

- demand comparisons become easier when every core variable is complete
- the dataset is suitable for first-pass analysis, not for claiming causal identification

### Teacher notes

- use this package to introduce the distinction between static correlation and dynamic adjustment
- emphasize that the oil price is a global benchmark
- tell students that the lagged dependent variable is a teaching device for short-run versus long-run interpretation

### TA notes

- check whether students confuse `real_oil_price` with a country retail price
- check whether they interpret the baseline elasticity as causal
- check whether they include year fixed effects when discussing a common benchmark price

### AI-agent notes

- give the agent the unit of observation first
- ask the agent to report missingness before modeling
- instruct the agent to label the price as a benchmark price

## Package 2 details

### Observation unit

- month

### Data range

- 424 rows
- date range: 1990-09-01 to 2026-02-01

### Variables

Core columns:

- `date`
- `gasoline_consumption`
- `gasoline_price_nominal`
- `cpi_index`
- `disposable_income_real`
- `unemployment_rate`
- `industrial_production_index`
- `year`
- `month`
- `gasoline_price_real`
- `recession_dummy`
- `covid_dummy`
- `data_quality_flag`

### Missingness

- `gasoline_consumption`: 0.0%
- `gasoline_price_nominal`: 0.0%
- `gasoline_price_real`: 0.2%
- `cpi_index`: 0.2%
- `disposable_income_real`: 0.0%
- `unemployment_rate`: 0.2%
- `industrial_production_index`: 0.0%

Interpretation:

- the series is already mostly ready for teaching
- the tiny amount of missingness is due to source-series alignment at the edges

## Package 3 details

### Observation unit

- country-year

### Data range

- 462 rows
- 30 countries
- year range: 2010 to 2025

### Variables

Core columns:

- `country`
- `iso_code`
- `year`
- `ev_sales_share`
- `ev_sales`
- `container_port_traffic`

### Missingness

Expected structure after merge:

- `ev_sales_share`: 0.0%
- `ev_sales`: 0.0%
- `container_port_traffic`: 26.4%

Interpretation:

- EV data only starts in 2010/2011 for many countries
- port traffic is missing for some countries and years, so it should be treated as an extension variable, not a core variable

### Teacher notes

- use this package only after the core demand lessons
- frame it as structural change and substitution rather than a core elasticity estimate

### TA notes

- check whether students try to make this package part of the main elasticity result
- check whether they over-interpret missing port traffic as zero activity

### AI-agent notes

- treat this package as optional extension context
- avoid combining it with the main elasticity analysis unless the prompt explicitly asks for it

## Three analyses and how to do them

### 1. Demand

Question:

- how does oil demand differ across countries and over time?

Recommended data:

- Package 1

Method:

- start with plots of `oil_consumption`, `oil_consumption_per_capita`, and `gdp_per_capita`
- use log transforms for scale interpretation
- keep the first pass descriptive
- then move to a textbook-style dynamic demand specification

Two-layer structure:

1. static demand layer:
   - describe the cross-country relationship between quantity and scale variables
   - use plots and a fixed-effects panel regression
2. dynamic demand layer:
   - add lagged demand to show adjustment over time
   - interpret the result as short-run versus long-run demand

Method principle:

- demand is usually easier to teach as a relationship between quantity and scale variables before moving to elasticity
- the static picture gives intuition, but the dynamic model is what connects the repo back to the textbook

Practical workflow:

1. plot country comparisons
2. plot time trends
3. compare low-income versus high-income countries
4. estimate a static panel model first
5. then add lagged demand to recover short-run and long-run effects

Result from the current teaching sample:

- the sample is broad enough to show clear cross-country differences
- the data support a transparent discussion of demand growth, but not a claim of causal oil-price effects
- the sample is also suitable for a partial-adjustment extension, but the price variable is a benchmark price and should not be called a country retail price

### 2. Income elasticity

Question:

- how strongly does oil consumption respond to income?

Recommended data:

- Package 1

Suggested model:

```text
ln(oil_consumption_it) = a_i + b0 * ln(gdp_per_capita_it) + c * ln(population_it) + rho * ln(oil_consumption_i,t-1) + u_it
```

Two-layer structure:

1. static income elasticity layer:
   - estimate the contemporaneous income coefficient with country effects
2. dynamic income elasticity layer:
   - add lagged consumption so the teacher can explain adjustment and persistence

Why this works:

- log-log coefficients are elasticities
- a 1% increase in income is associated with approximately `b%` change in oil consumption
- adding lagged consumption lets the teacher explain short-run versus long-run adjustment
- short-run income elasticity is the contemporaneous coefficient
- long-run income elasticity is the contemporaneous coefficient divided by `1 - rho`
- the dynamic version is closer to the textbook discussion, while the static version is the cleanest first classroom demonstration

Result from a simple baseline fit on the teaching sample:

- income elasticity on `ln(gdp_per_capita)` is about `0.27` to `0.34` depending on whether the benchmark oil price is included
- population elasticity is about `1.06` to `1.11`
- in the textbook-style dynamic extension, the exact coefficient should be re-estimated after adding the lag term, so the current baseline numbers should be treated as a teaching benchmark rather than a final elasticity estimate

Interpretation:

- the income effect is positive and economically intuitive
- the result is suitable for teaching elasticity interpretation, not for a causal claim
- the dynamic version is closer to the classroom definition of short-run and long-run elasticity
- the benchmark oil price should be treated as a global reference price, not a country-specific retail price

### 3. Demand function

Question:

- how do price, income, and structural variables jointly explain demand?

Recommended data:

- Package 1 for cross-country demand
- Package 2 for U.S. short-run demand

Suggested cross-country model:

```text
ln(oil_consumption_it) = a_i + b1 * ln(gdp_per_capita_it) + b2 * ln(population_it) + b3 * ln(real_oil_price_t) + rho * ln(oil_consumption_i,t-1) + u_it
```

Suggested U.S. monthly model:

```text
ln(gasoline_consumption_t) = a + b1 * ln(gasoline_price_real_t) + b2 * ln(disposable_income_real_t) + b3 * unemployment_rate_t + b4 * ln(industrial_production_index_t) + rho * ln(gasoline_consumption_t-1) + month effects + error
```

Method principle:

- the demand function is the textbook equation that links quantity, price, and income
- log-log form makes coefficients directly readable as elasticities
- fixed effects help absorb time-invariant differences across countries or seasonal differences across months
- the lagged dependent variable gives a short-run elasticity and a long-run elasticity instead of only a one-period association
- for the cross-country panel, avoid putting a full year fixed effect on top of the benchmark oil price, because the price is common across countries and would be collinear with year shocks
- if the goal is to stay in route A and avoid adding more data, treat these as teaching approximations rather than exact textbook replications

Two-layer structure:

1. cross-country demand layer:
   - use the panel to show how demand responds to income, population, and benchmark price
2. U.S. short-run demand layer:
   - use monthly gasoline data to show a short-run response with seasonality and macro controls

Baseline result from the current files:

- cross-country price elasticity is about `-0.10` in a simple country-effects specification
- cross-country income elasticity is about `0.34` in the same baseline
- the U.S. monthly level regression is unstable in sign, which is actually a useful teaching point: time-series demand can be distorted by trend and macro co-movement
- the dynamic version should be treated as the textbook extension, so the current baseline numbers are provisional until the lag structure is estimated explicitly
- because route A avoids adding new datasets, the long-run interpretation should be presented as an approximation based on lagged adjustment, not as a fully re-estimated textbook demand system

What to tell students:

- the model is useful for intuition
- the sign and size of time-series coefficients can move a lot when trend and seasonality are not handled carefully
- this is exactly why teachers should show both the model and its limitations
- the repo is not trying to force the textbook coefficient, but to recreate the textbook logic with transparent public data

### Teacher notes

- use the cross-country layer first to teach the structure of a demand function
- move to the U.S. monthly layer only after students understand benchmark price versus proxy consumption
- treat the dynamic version as the textbook extension, not as the final empirical answer

### TA notes

- check whether students call the cross-country coefficient a retail price elasticity
- check whether they report whether their specification is static or dynamic
- check whether they distinguish the two layers when presenting results

### AI-agent notes

- tell the agent which layer is being analyzed before asking for code
- require the agent to state short-run or long-run explicitly
- require the agent to avoid mixing the two layers in one unlabelled result table

## AI agent collaboration rules

Give the AI agent:

- the target file
- the unit of observation
- the exact dependent variable
- the exact variables to keep
- the allowed missing-value rule
- the expected output format

Do not ask the AI agent to:

- infer unit conversions silently
- invent missing values
- mix monthly and yearly data without an explicit merge rule
- treat benchmark oil price as a country retail price

## Minimal prompt template for students

```text
Use the file [target file].
Tell me the unit of observation, the dependent variable, and the main X variables.
Check missingness.
Suggest the simplest regression that matches the teaching goal.
Explain the result in plain English for a management class.
```

## Bottom line

If the goal is teacher-friendly and student-friendly, the best pattern is:

- one layer, one package
- very small variable set
- explicit missingness note
- simple baseline model first
- AI agent used as a helper, not as a replacement for thinking
- when the teaching goal is elasticity, always state whether you are reporting short-run or long-run effects
- when using Package 1, explicitly say that `real_oil_price` is a benchmark price
- when using Package 2, explicitly say that `gasoline_consumption` is an EIA product-supplied proxy
- if route A is chosen, explain that the repo is an extension of the textbook logic using the same public-data backbone, not a line-by-line replication of the textbook sample
- route A is the recommended default when you want to avoid adding new datasets and still keep the project closely connected to the textbook

## Suggested default wording

- "This repository extends the textbook logic with transparent public data."
- "Elasticities are presented as teaching approximations unless the model is explicitly dynamic."
- "Price variables are benchmark references unless the package states otherwise."
- "Gasoline consumption is treated as an EIA product-supplied proxy."
